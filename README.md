# AoT vs CoT Comparison Tool

A visual comparison tool for **Atom of Thoughts (AoT)** and **Chain of Thoughts (CoT)** reasoning approaches in Large Language Models.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)
![LiteLLM](https://img.shields.io/badge/LiteLLM-1.40+-green.svg)

## Features

- **Side-by-side comparison** of CoT and AoT reasoning approaches
- **Metrics visualization** with reduction percentages
- **Atom dependency graph** visualization
- **Interactive UI** with sample problems
- **Multi-model support** via LiteLLM (OpenAI, Anthropic, Google, local models)

## Metrics Tracked

| Metric | Description |
|--------|-------------|
| **Latency** | Total time to solve the problem |
| **Tokens** | Input, output, and total token usage |
| **Cost** | Estimated API cost |
| **LLM Calls** | Number of API calls made |
| **Reduction %** | Percentage improvement of AoT over CoT |
| **Atom Count** | Number of sub-problems created (AoT only) |

## Quick Start

### 1. Clone the repository

```bash
cd aot-vs-cot-comparison
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up your API key

Create a `.env` file:

```bash
OPENAI_API_KEY=your-api-key-here
# Or use Anthropic/Google keys
ANTHROPIC_API_KEY=your-anthropic-key
GOOGLE_API_KEY=your-google-key
```

Or enter the API key directly in the sidebar.

### 4. Run the application

```bash
streamlit run app.py
```

### 5. Open your browser

Navigate to `http://localhost:8501`

## Project Structure

```
aot-vs-cot-comparison/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── src/
│   ├── __init__.py
│   ├── llm_client.py         # LiteLLM wrapper
│   ├── prompts.py            # Prompt templates
│   ├── metrics.py            # Metrics collection
│   ├── cot_engine.py         # Chain of Thoughts implementation
│   └── aot_engine.py         # Atom of Thoughts implementation
├── components/
│   ├── __init__.py
│   ├── input_panel.py        # Problem input UI
│   ├── metrics_panel.py      # Metrics visualization
│   └── reasoning_viz.py      # Reasoning flow visualization
├── sample_problems/
│   └── problems.json         # Sample test problems
└── assets/
    └── styles.css            # Custom CSS styles
```

## How It Works

### Chain of Thoughts (CoT)

1. Takes a problem as input
2. Sends a single prompt asking the model to "think step by step"
3. Parses the response into individual reasoning steps
4. Extracts the final answer

```
Problem → [LLM: Think step by step] → Step 1 → Step 2 → ... → Final Answer
```

### Atom of Thoughts (AoT)

1. **Decomposition**: Breaks the problem into atomic sub-problems
2. **Dependency Analysis**: Identifies which atoms depend on others
3. **Parallel Solving**: Solves independent atoms in parallel
4. **Aggregation**: Combines atom solutions into the final answer

```
Problem → [Decompose] → Atom 1 ─┐
                      → Atom 2 ─┼→ [Aggregate] → Final Answer
                      → Atom 3 ─┘
```

## Example Comparison

| Metric | CoT | AoT | Reduction |
|--------|-----|-----|-----------|
| Latency | 4.2s | 2.8s | ↓ 33.3% |
| Tokens | 1,250 | 890 | ↓ 28.8% |
| Cost | $0.045 | $0.032 | ↓ 28.9% |
| LLM Calls | 1 | 5 | ↑ 400% |

## Visualization Features

- **Summary Cards**: Quick overview of key metrics with reduction percentages
- **Bar Charts**: Side-by-side comparison of all metrics
- **Radar Chart**: Multi-dimensional performance analysis
- **Atom Graph**: Interactive visualization of atom dependencies
- **Reasoning Trace**: Step-by-step view of both approaches

## Supported Models

Via LiteLLM, the tool supports:

- **OpenAI**: GPT-4o, GPT-4o-mini, GPT-4-turbo
- **Anthropic**: Claude 3.5 Sonnet, Claude 3 Haiku
- **Google**: Gemini 1.5 Pro, Gemini 1.5 Flash
- **Local**: Ollama models (Llama, Mistral, etc.)

## Sample Problems

The tool includes built-in sample problems across categories:

- **Math**: Arithmetic, percentages, word problems
- **Logic**: Syllogisms, deduction puzzles
- **Planning**: Task scheduling, dependencies
- **Code**: Loop analysis, recursion tracing

## Configuration

### Environment Variables

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | OpenAI API key |
| `ANTHROPIC_API_KEY` | Anthropic API key |
| `GOOGLE_API_KEY` | Google AI API key |

### Advanced Options

- **Parallel Atoms**: Enable/disable parallel solving of independent atoms
- **Temperature**: Control response creativity (0.0 - 1.0)
- **Max Tokens**: Limit response length per LLM call

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

MIT License - feel free to use and modify for your projects.

## Acknowledgments

- [LiteLLM](https://github.com/BerriAI/litellm) for unified LLM access
- [Streamlit](https://streamlit.io/) for the web framework
- [Plotly](https://plotly.com/) for interactive visualizations
