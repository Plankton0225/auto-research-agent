from core.llm import ask_llm
import json

def generate_code(parsed_info, framework="pytorch", config=None):
    """Generate code based on parsed paper information and framework choice"""
    prompt = f"""You are an expert machine learning researcher. Generate complete, runnable code for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Complete, runnable code
2. Modular structure with clear separation
3. Include data loading pipeline
4. Include model architecture
5. Include training loop
6. Include evaluation metrics
7. Add comments explaining key components
8. Handle edge cases gracefully
9. Use best practices for the framework

Return as a complete code block with:
- Imports
- Configuration class
- Data loading module
- Model architecture
- Training script
- Evaluation script

Use {framework} syntax and best practices."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def generate_model_architecture(parsed_info, framework="pytorch"):
    """Generate just the model architecture"""
    prompt = f"""Generate the model architecture code for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Complete model class with forward pass
2. Support for training mode and evaluation mode
3. Proper layer initialization
4. Support for common features (gradient checkpointing, mixed precision, etc.)
5. Include type hints and docstrings

Return as a complete code block."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def generate_training_loop(parsed_info, config, framework="pytorch"):
    """Generate the training loop"""
    prompt = f"""Generate the training loop code for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Configuration:
{json.dumps(config, indent=2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Complete training loop with:
   - Data loading
   - Forward pass
   - Loss computation
   - Backward pass
   - Optimizer step
   - Logging (loss, metrics, etc.)
   - Checkpointing
2. Support for early stopping
3. Support for learning rate scheduling
4. Support for gradient clipping
5. Handle potential errors gracefully

Return as a complete function."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def generate_data_pipeline(parsed_info, framework="pytorch"):
    """Generate data loading and preprocessing code"""
    prompt = f"""Generate data loading and preprocessing code for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent-2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Complete data pipeline with:
   - Dataset class
   - DataLoader setup
   - Data augmentation
   - Normalization
   - Train/val/test splitting
2. Handle common dataset formats
3. Include data collation for batching
4. Support for data prefetching

Return as a complete code block."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def generate_evaluation_script(parsed_info, framework="pytorch"):
    """Generate evaluation script"""
    prompt = f"""Generate an evaluation script for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent=2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Load trained model
2. Evaluate on test set
3. Compute evaluation metrics
4. Save results
5. Optional: visualization and logging
6. Handle inference mode properly

Return as a complete script."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def generate_inference_code(parsed_info, framework="pytorch"):
    """Generate inference/prediction code"""
    prompt = f"""Generate inference code for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent-2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Load trained model
2. Define prediction function
3. Handle input preprocessing
4. Output predictions with confidence scores if applicable
5. Handle different input formats

Return as a complete module."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def generate_data_augmentation(parsed_info, framework="pytorch"):
    """Generate data augmentation code"""
    prompt = f"""Generate data augmentation code for the following research project.

Research Project Information:
{json.dumps(parsed_info, indent-2, ensure_ascii=False)}

Framework: {framework.upper()}

Requirements:
1. Define augmentation transforms
2. Handle train/val/test separately
3. Support common augmentations
4. Include randomness for training, deterministic for val/test
5. Return complete transforms configuration

Return as a complete code block."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()
