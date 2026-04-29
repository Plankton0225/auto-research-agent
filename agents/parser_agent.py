from core.llm import ask_llm
import json

def parse_paper_full(text):
    """Parse the full paper structure and extract all key components"""
    prompt = f"""You are an expert research assistant. Parse the following paper and extract all critical information needed for reproduction.

Paper Content:
{text}

Extract and organize the following information:

1. Abstract and Introduction
   - Research problem
   - Main contributions
   - Key challenges

2. Methodology
   - Model architecture (detailed description)
   - Loss functions
   - Training algorithm
   - Hyperparameters (learning rate, batch size, epochs, etc.)
   - Optimizers
   - Regularization techniques
   - Evaluation metrics

3. Experimental Setup
   - Datasets used
   - Data preprocessing
   - Training details
   - Evaluation procedure
   - Baselines compared

4. Results
   - Quantitative results
   - Qualitative findings
   - Ablation studies

5. Implementation Details
   - Libraries/frameworks used (if mentioned)
   - Code availability (GitHub link, etc.)
   - Implementation notes

Return as structured JSON format:
{{
  "abstract": "...",
  "introduction": {{
    "problem": "...",
    "contributions": ["...", "..."],
    "challenges": ["...", "..."]
  }},
  "methodology": {{
    "model_architecture": {{
      "description": "...",
      "layers": ["...", "..."],
      "key_components": ["...", "..."]
    }},
    "loss_function": {{
      "name": "...",
      "formula": "...",
      "justification": "..."
    }},
    "training_algorithm": {{
      "algorithm": "...",
      "hyperparameters": {{
        "learning_rate": "...",
        "batch_size": "...",
        "epochs": "...",
        "optimizer": "...",
        "weight_decay": "...",
        "momentum": "..."
      }},
      "details": "..."
    }},
    "regularization": ["...", "..."],
    "evaluation_metrics": ["...", "..."]
  }},
  "experimental_setup": {{
    "datasets": {{
      "dataset_name": {{
        "description": "...",
        "size": "...",
        "preprocessing": "...",
        "split": "..."
      }}
    }},
    "data_preprocessing": ["...", "..."],
    "training_details": "...",
    "evaluation_procedure": "...",
    "baselines": ["...", "..."]
  }},
  "results": {{
    "quantitative": {{
      "experiment_name": {{
        "metric": value,
        "description": "..."
      }}
    }},
    "qualitative": "...",
    "ablation_studies": ["...", "..."]
  }},
  "implementation_details": {{
    "libraries": ["...", "..."],
    "code_availability": "...",
    "implementation_notes": "..."
  }}
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def extract_training_config(parsed_info):
    """Extract training-specific configuration"""
    prompt = f"""From the following parsed paper information, extract training configuration details:

{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Extract and return a clean, structured configuration:
1. Learning rate and schedule
2. Batch size and gradient accumulation
3. Number of epochs
4. Optimizer details
5. Regularization parameters
6. Training details (precision, mixed precision, distributed training, etc.)

Return as JSON:
{{
  "learning_rate": "...",
  "learning_rate_schedule": "...",
  "batch_size": "...",
  "gradient_accumulation_steps": "...",
  "epochs": "...",
  "optimizer": {{
    "name": "...",
    "params": {{}}
  }},
  "regularization": {{
    "weight_decay": "...",
    "dropout": "...",
    "label_smoothing": "..."
  }},
  "training_details": {{
    "precision": "...",
    "mixed_precision": "...",
    "distributed": "...",
    "checkpointing": "..."
  }}
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def extract_model_architecture(parsed_info):
    """Extract model architecture details"""
    prompt = f"""From the following parsed paper information, extract the model architecture:

{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Extract:
1. High-level architecture description
2. Each layer/component with specifications
3. Input/output dimensions
4. Key operations
5. Special components (attention mechanisms, residual connections, etc.)

Return as JSON:
{{
  "description": "...",
  "layers": [
    {{
      "name": "...",
      "type": "...",
      "input_dim": "...",
      "output_dim": "...",
      "parameters": {{}}
    }}
  ],
  "input_shape": "...",
  "output_shape": "...",
  "special_components": ["...", "..."]
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def extract_dataset_info(parsed_info):
    """Extract dataset information"""
    prompt = f"""From the following parsed paper information, extract dataset details:

{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Extract:
1. Dataset names and sources
2. Sizes (train/val/test)
3. Data splits
4. Preprocessing steps
5. Any special considerations

Return as JSON:
{{
  "datasets": [
    {{
      "name": "...",
      "source": "...",
      "train_size": "...",
      "val_size": "...",
      "test_size": "...",
      "splits": {{"train": "...", "val": "...", "test": "..."}},
      "preprocessing": ["...", "..."],
      "special_considerations": "..."
    }}
  ]
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}
