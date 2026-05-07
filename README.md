# SDN-IntelliGuard
AI-Driven Autonomous Network Security Orchestration based on P4 and Multi-Agent Collaboration.

## 1. System Architecture
The system creates a closed-loop network defense mechanism using LLM reasoning and P4Runtime.

```mermaid
graph TB
  subgraph Physical_Layer[Physical Layer: Mininet]
    Attacker((Threat Source))
    DP[Data Plane: P4 Switches]
  end
  subgraph Control_Layer[Control Layer: SDN]
    CP[Ryu Controller]
  end
  subgraph Intelligence_Layer[Intelligence Layer: AI Agents]
    MA[Monitoring Agent]
    RA[Reasoning Agent]
    EA[Execution Agent]
  end
  AI_API[Gemini/GPT API]
  DP ==>>|Telemetry| CP
  CP ==>>|Metrics| MA
  MA ==>|Anomaly| RA
  RA <-->|Analysis| AI_API
  RA ==>|Decision| EA
  EA ==>|Rules| CP
  CP ==>>|Update| DP
```

## 2. Quick Start
1. Run Ryu controller: `ryu-manager controller/ryu_app.py`
2. Start orchestrator: `python agents/reasoning_agent.py`
