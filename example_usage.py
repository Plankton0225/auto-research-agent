"""
Example usage of the Multi-Agent Research Reproduction System
"""
import os
from main import MultiAgentResearchReproduction

def example_basic_usage():
    """Example 1: Basic usage - run full pipeline"""
    print("=" * 60)
    print("Example 1: Basic Usage")
    print("=" * 60)

    # Initialize with API key (or set via environment variable)
    system = MultiAgentResearchReproduction(
        api_key=os.getenv("OPENAI_API_KEY")  # Can also pass directly
    )

    # Run the full reproduction pipeline
    results = system.run_pipeline(
        paper_path="sample_paper.txt",
        framework="pytorch"
    )

    # Save results
    system.save_results(output_dir="results/basic_example")

    print("\n✅ Basic example completed!")

def example_debug_cycle():
    """Example 2: Debug cycle with chain-of-thought"""
    print("\n" + "=" * 60)
    print("Example 2: Debug Cycle")
    print("=" * 60)

    system = MultiAgentResearchReproduction()

    # Run debug cycle
    debug_result = system.run_debug_cycle()

    if debug_result.get("success"):
        print("✅ Code was fixed and runs successfully!")
    else:
        print("⚠️  Code still has issues, but debugging was applied")

    system.save_results(output_dir="results/debug_example")

def example_evaluation():
    """Example 3: Evaluation phase"""
    print("\n" + "=" * 60)
    print("Example 3: Evaluation Phase")
    print("=" * 60)

    system = MultiAgentResearchReproduction()

    # Run evaluation
    eval_result = system.run_evaluation()

    print("\nEvaluation Result:")
    print(f"Status: {eval_result['status']}")
    print(f"Paper Metrics: {eval_result['paper_metrics']}")
    print(f"Next Steps: {eval_result['next_steps']}")

    system.save_results(output_dir="results/evaluation_example")

def example_specific_components():
    """Example 4: Use individual agents"""
    print("\n" + "=" * 60)
    print("Example 4: Individual Agent Usage")
    print("=" * 60)

    system = MultiAgentResearchReproduction()

    # Example: Just extract components
    print("\nExtracting training configuration...")
    config = system.results.get("training_config")
    if config:
        print(f"Learning Rate: {config.get('learning_rate', 'Not specified')}")
        print(f"Batch Size: {config.get('batch_size', 'Not specified')}")
        print(f"Optimizer: {config.get('optimizer', {}).get('name', 'Not specified')}")

    # Example: Generate specific components
    print("\nGenerating Dockerfile...")
    dockerfile = system.results.get("training_config")  # This would need actual code
    # In practice, you'd call the environment_agent directly:
    # from agents.environment_agent import generate_dockerfile
    # dockerfile = generate_dockerfile(parsed_info)
    # print(dockerfile[:200] + "...")

if __name__ == "__main__":
    # Set your API key here
    # os.environ["OPENAI_API_KEY"] = "your-api-key-here"

    # Example 1: Basic usage
    example_basic_usage()

    # Example 2: Debug cycle
    example_debug_cycle()

    # Example 3: Evaluation
    example_evaluation()

    # Example 4: Individual components
    example_specific_components()

    print("\n" + "=" * 60)
    print("All examples completed!")
    print("=" * 60)
