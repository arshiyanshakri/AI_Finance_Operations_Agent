flowchart
    A["User enters a question"] --> B["Python Application"]
    B --> C["Gemini LLM"]
    C --> D{"Is a tool required?"}
    D -->|No| E["Generate direct response"]
    D -->|Yes| F["Return tool name and arguments"]
    F --> G["Python validates and executes tool"]
    G --> H["SQLite Database"]
    H --> I["Structured query results"]
    I --> J["Python sends results to Gemini"]
    J --> C
    E --> K["Display answer to user"]