# Telemetry review

Infras companion for the onboarding skill. Check only the relevant flags in the
running workload. Never print a container environment or attach a raw capture.
Compare the redacted observations with the deployment manifest and the installed
release's documentation. An unset flag does not prove that a request left the host.

| Workload | Check | Interpretation to verify for this release |
|---|---|---|
| vLLM | `VLLM_NO_USAGE_STATS=1` or `DO_NOT_TRACK=1` | Opt out of usage reports. See the [vLLM preset](../presets/vllm.md). |
| Infinity | `INFINITY_ANONYMOUS_USAGE_STATS=0` or `DO_NOT_TRACK=1` | Opt out of anonymous usage reporting. |
| Open WebUI | `ENABLE_VERSION_UPDATE_CHECK=false` | Disable update checks. This alone says nothing about other traffic. |
| Gradio, Chroma, Ray | `GRADIO_ANALYTICS_ENABLED`, `ANONYMIZED_TELEMETRY`, `RAY_USAGE_STATS_ENABLED` | Check analytics settings for each component in use. |

Record the component, version, effective flag and uncertainty in its host's Stacks
section. If the owner requests a change, get approval for the rollout and rollback,
then verify the running configuration. Never change a service during onboarding.
