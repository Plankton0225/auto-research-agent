# Auto Research Agent 🤖

A multi-agent system that automatically reproduces research papers from scratch. Solves the core pain points of "hard to reproduce papers", "hard to run code", and "complex environment setup".

## Features

### 📄 Multi-Agent Architecture

The system uses **5 specialized agents** working in collaboration:

1. **Parser Agent** - Analyzes papers and extracts:
   - Research problem and contributions
   - Model architecture details
   - Loss functions and training algorithms
   - Hyperparameters and experimental setup
   - Datasets and preprocessing
   - Quantitative results

2. **Code Generation Agent** - Generates complete code with:
   - Multiple frameworks support (PyTorch, TensorFlow)
   - Modular structure
   - Data loading pipeline
   - Model architecture
   - Training loop
   - Evaluation scripts

3. **Environment Agent** - Automates setup with:
   - `requirements.txt` generation
   - `Dockerfile` creation
   - `setup.py` configuration
   - Dependency conflict detection and resolution

4. **Debug Agent** - Uses chain-of-thought reasoning to:
   - Analyze and identify root causes of errors
   - Auto-fix code issues
   - Validate code structure
   - Generate test cases

5. **Evaluation Agent** - Provides comprehensive analysis:
   - Extract paper metrics
   - Compare with reproduction results
   - Generate deviation analysis reports
   - Evaluate against baselines

### 🔄 Full Automation Pipeline

Complete research reproduction workflow:
```
Paper → Parsed Info → Code → Environment Setup → Validation → Debug → Evaluation → Results
```

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Set your API key
export OPENAI_API_KEY="your-api-key-here"
```

## Quick Start

### Basic Usage

```bash
python main.py --paper sample_paper.txt --framework pytorch
```

### With Debug Cycle

```bash
python main.py --paper sample_paper.txt --debug
```

### With Evaluation

```bash
python main.py --paper sample_paper.txt --evaluate
```

### Full Pipeline

```bash
python main.py --paper sample_paper.txt --debug --evaluate --output results/
```

## Usage Examples

See [example_usage.py](example_usage.py) for comprehensive examples:

```python
from main import MultiAgentResearchReproduction

# Initialize system
system = MultiAgentResearchReproduction()

# Run full pipeline
results = system.run_pipeline(
    paper_path="sample_paper.txt",
    framework="pytorch"
)

# Run debug cycle
debug_result = system.run_debug_cycle()

# Run evaluation
eval_result = system.run_evaluation()

# Save all results
system.save_results(output_dir="results/")
```

## Project Structure

```
auto-research-agent/
├── agents/
│   ├── parser_agent.py          # Paper parsing and information extraction
│   ├── code_agent.py            # Code generation for multiple frameworks
│   ├── environment_agent.py     # Environment setup (requirements, Docker)
│   ├── debug_agent.py           # Chain-of-thought debugging
│   └── eval_agent.py            # Evaluation and metrics comparison
├── core/
│   └── llm.py                   # LLM interface wrapper
├── main.py                      # Main pipeline orchestration
├── example_usage.py             # Usage examples
├── sample_paper.txt             # Example paper file
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Output

After running, you'll get:

- **generated_code.py** - Complete implementation code
- **requirements.txt** - Python dependencies
- **Dockerfile** - Container configuration
- **setup.py** - Package setup script
- **test_cases.py** - Test cases for validation
- **results/** - Detailed analysis and logs

## Key Capabilities

### 📊 Paper Analysis
- Extract structured information from papers
- Identify all critical components (model, data, training)
- Document experimental setup

### 💻 Code Generation
- Generate runnable PyTorch/TensorFlow code
- Support for both research and production code
- Include best practices and error handling

### 🛠️ Auto Debugging
- Chain-of-thought error analysis
- Root cause identification
- Automatic code fixes
- Test case generation

### 📈 Evaluation
- Metric extraction from papers
- Comparison with reproduction results
- Deviation analysis
- State-of-the-art comparison

### 🐳 Environment Setup
- Automatic dependency generation
- Docker container creation
- Dependency conflict detection

## Requirements

- Python 3.9+
- OpenAI API key (GPT-4o-mini recommended)
- 1GB+ free disk space

## Limitations

- Requires internet access for LLM API calls
- Actual model training requires GPU and sufficient compute
- Evaluation phase needs actual model training and data

## Contributing

This is a research tool for academic use. Contributions are welcome!

## License

MIT License
