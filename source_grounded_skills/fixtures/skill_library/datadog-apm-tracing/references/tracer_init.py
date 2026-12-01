from ddtrace import tracer

tracer.configure(
    hostname="datadog-agent",
    port=8126,
    trace_propagation_style_inject=["tracecontext", "datadog"],
    trace_propagation_style_extract=["tracecontext", "datadog"],
)
