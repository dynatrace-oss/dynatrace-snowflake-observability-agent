"""Main DynatraceSnowAgent file"""

##region ------------------------------ IMPORTS  -----------------------------------------
# Source-only imports
#
#
# Copyright (c) 2025 Dynatrace Open Source
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#
#
from dtagent import AbstractDynatraceSnowAgentConnector
from dtagent.otel.export_stats import ExportStatsCollector
from dtagent.otel.otel_manager import OtelManager
from dtagent.version import VERSION
from dtagent.util import is_regular_mode

##endregion COMPILE_REMOVE

##region ------------------------------ GENERAL_IMPORTS  -----------------------------------------
# DO NOT OPTIMIZE THOSE IMPORTS
# This is the set of imports in the final version of script after running compile and build
# All blocks and lines marked as COMPILE_REMOVE will be removed in the compiled version

import types
import sys
import re
import json
import uuid
import time
import logging
import datetime
import threading

from types import NoneType
from typing import Tuple, Dict, List, Callable, Generator, Any, Union, Optional, Literal
from enum import Enum
from abc import ABC, abstractmethod
import pandas as pd

from snowflake import snowpark
from snowflake.snowpark.functions import col
from snowflake.snowpark.exceptions import SnowparkSQLException

from opentelemetry.trace import SpanKind, INVALID_SPAN_ID, INVALID_TRACE_ID
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider, Tracer, SpanLimits
from opentelemetry.sdk.trace.id_generator import RandomIdGenerator
from opentelemetry.sdk._logs import LoggerProvider
from opentelemetry._logs import SeverityNumber
from opentelemetry import version as otel_version

##endregion

##region ---------------------------- VARIABLES  -----------------------------------------

##endregion

##region ---------------------------- CODE  -----------------------------------------

##INSERT build/_version.py
##INSERT src/dtagent/context.py
##INSERT src/dtagent/util.py
##INSERT src/dtagent/config.py
##INSERT src/dtagent/otel/export_stats.py
##INSERT src/dtagent/otel/otel_manager.py
##INSERT src/dtagent/otel/ingest_warnings.py
##INSERT src/dtagent/otel/__init__.py
##INSERT build/_semantics.py
##INSERT src/dtagent/otel/spans.py
##INSERT src/dtagent/otel/metrics.py
##INSERT src/dtagent/otel/logs.py
##INSERT src/dtagent/otel/events/__init__.py
##INSERT src/dtagent/otel/events/generic.py
##INSERT src/dtagent/otel/events/davis.py
##INSERT src/dtagent/otel/events/bizevents.py
##INSERT src/dtagent/plugins/*.py
##INSERT src/dtagent/__init__.py

##endregion CODE

# ----------------------------------------------------------------------------------
# ------------                       MAIN entry                         ------------
# ----------------------------------------------------------------------------------


class DynatraceSnowAgent(AbstractDynatraceSnowAgentConnector):
    """Main DynatraceSnowAgent class managing plugins executions"""

    def process(self, sources: List, run_proc: bool = True) -> Dict[str, Union[Dict[str, int], str]]:
        """Starts plugins specified in sources executions

        Args:
            sources (List): List of measurement sources (plugins) to execute
            run_proc (bool): Whether to actually run the preparation procedures and log results

        Returns:
            Dict[str,Union[Dict[str,int],str]]: A dictionary with plugin names as keys and their
            processing results (telemetry counts dictionary) or error message (if requested source is not implemented) as values.

            Example:
            {
                "plugin_name": {
                    "dsoa.run.results": {
                        "context_name": {
                            "entries": 10,
                            "log_lines": 100,
                            "metrics": 5,
                            "events": 2
                        }
                    },
                    "dsoa.run.id": "uuid_string"
                },
                "some_other_plugin": "not_implemented"
            }

        """
        # --- processing measurement sources
        import inspect
        from dtagent import LOG  # COMPILE_REMOVE
        from dtagent.otel import NO_OP_TELEMETRY  # COMPILE_REMOVE
        from dtagent.context import RUN_PLUGIN_KEY, RUN_ID_KEY, RUN_VERSION_KEY  # COMPILE_REMOVE

        results: dict = {}

        for source in sources:
            from dtagent.plugins import _get_plugin_class  # COMPILE_REMOVE

            plugin_name, contexts = source, None
            if ":" in source:
                plugin_name, ctx_str = source.split(":", 1)
                contexts = [c.strip() for c in ctx_str.split(",")]

            c_source = _get_plugin_class(plugin_name)
            run_id = str(uuid.uuid4().hex)
            if inspect.isclass(c_source):  # a name that is not a plugin must not be attributed any statistics or User-Agent segment
                ExportStatsCollector.set_plugin(plugin_name, run_id)  # export statistics are attributed to the plugin that is running
                OtelManager.set_current_plugin(plugin_name)  # the plugin is reported in the User-Agent of every request

            if inspect.isclass(c_source) and contexts:
                known_contexts = getattr(c_source, "PLUGIN_CONTEXTS", ())
                unknown = set(contexts) - set(known_contexts)
                if unknown:
                    LOG.warning("Unknown contexts %s for plugin %s. Known: %s", unknown, plugin_name, known_contexts)

            if inspect.isclass(c_source):
                #
                # running the plugin
                #

                if is_regular_mode(self._session):
                    self._session.query_tag = json.dumps(
                        {RUN_VERSION_KEY: str(VERSION), RUN_PLUGIN_KEY: c_source.PLUGIN_NAME, RUN_ID_KEY: run_id}
                    )

                self.report_execution_status(status="STARTED", task_name=source, exec_id=run_id, plugin_name=plugin_name)

                plugin_telemetry_allowed = (
                    set(
                        self._configuration.get(
                            plugin_name=plugin_name, key="TELEMETRY", default_value=["logs", "spans", "metrics", "events", "biz_events"]
                        )
                    )
                    & self.telemetry_allowed
                )

                try:
                    results[source] = c_source(
                        plugin_name=plugin_name,
                        session=self._session,
                        configuration=self._configuration,
                        logs=self._logs if "logs" in plugin_telemetry_allowed else NO_OP_TELEMETRY,
                        spans=self._spans if "spans" in plugin_telemetry_allowed else NO_OP_TELEMETRY,
                        metrics=self._metrics if "metrics" in plugin_telemetry_allowed else NO_OP_TELEMETRY,
                        events=self._events if "events" in plugin_telemetry_allowed else NO_OP_TELEMETRY,
                        bizevents=self._biz_events if "biz_events" in plugin_telemetry_allowed else NO_OP_TELEMETRY,
                    ).process(run_id, run_proc, **({"contexts": contexts} if contexts else {}))
                    #

                    self.report_execution_status(
                        status="FINISHED", task_name=source, exec_id=run_id, details_dict=results[source], plugin_name=plugin_name
                    )
                    self._emit_ingest_warnings(plugin_name=plugin_name, run_id=run_id)
                    self._emit_acquisition_problems(plugin_name=plugin_name, run_id=run_id)
                except RuntimeError as e:
                    self._emit_ingest_warnings(plugin_name=plugin_name, run_id=run_id)
                    self._emit_acquisition_problems(plugin_name=plugin_name, run_id=run_id)
                    self.handle_interrupted_run(plugin_name, run_id, str(e))
            else:
                self.report_execution_status(status="FAILED", task_name=source, exec_id=run_id, plugin_name=plugin_name)
                results[source] = {"not_implemented": c_source}
                LOG.warning(f"""Requested measuring source {plugin_name} that is not implemented: {results[source]}""")

            # delivering the logs and spans of this plugin before the next one starts - also when it ended with an error and did not
            # flush them itself - so that their export is attributed to the right plugin
            self._logs.flush_logs()
            self._spans.flush_traces()

        return results


def main(session: snowpark.Session, sources: List) -> dict:
    """MAIN entry to this stored procedure - this is where the fun begins"""
    agent = DynatraceSnowAgent(session)
    try:
        results = agent.process(sources)
    finally:
        try:
            agent.teardown()
        finally:
            agent.persist_export_stats()  # after teardown, so that the batches flushed there are counted too

    return results
