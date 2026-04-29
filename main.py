import os
import json
from pathlib import Path

# Import all agents
from agents.parser_agent import parse_paper_full, extract_training_config, extract_model_architecture, extract_dataset_info
from agents.code_agent import generate_code, generate_test_cases
from agents.environment_agent import generate_requirements, generate_dockerfile, check_dependency_conflicts, create_setup_script
from agents.debug_agent import debug_code_with_cot, validate_code_structure, generate_test_cases as generate_test_cases_debug
from agents.eval_agent import (
    extract_paper_metrics, evaluate_metrics, generate_deviation_report,
    compare_with_state_of_the_art
)

class MultiAgentResearchReproduction:
    """Multi-Agent system for research paper reproduction"""

    def __init__(self, api_key=None):
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
        self.results = {}
        self.logs = []

    def log(self, message, level="INFO"):
        """Log a message"""
        self.logs.append({"timestamp": None, "level": level, "message": message})
        print(f"[{level}] {message}")

    def run_pipeline(self, paper_path, framework="pytorch"):
        """Run the complete reproduction pipeline"""
        try:
            self.log("=" * 60)
            self.log("Starting Multi-Agent Research Reproduction Pipeline")
            self.log("=" * 60)

            # Step 1: Parse Paper
            self.log("\n[1/6] Parsing paper...")
            with open(paper_path, "r", encoding="utf-8") as f:
                paper_text = f.read()

            parsed = parse_paper_full(paper_text)
            self.results["parsed_info"] = parsed
            self.log("✅ Paper parsed successfully")

            # Step 2: Extract Components
            self.log("\n[2/6] Extracting paper components...")
            training_config = extract_training_config(parsed)
            model_arch = extract_model_architecture(parsed)
            dataset_info = extract_dataset_info(parsed)
            self.results["training_config"] = training_config
            self.results["model_architecture"] = model_arch
            self.results["dataset_info"] = dataset_info
            self.log("✅ Components extracted")

            # Step 3: Generate Code
            self.log("\n[3/6] Generating code...")
            code = generate_code(parsed, framework=framework)
            self.results["generated_code"] = code

            # Save initial code
            with open("generated_code.py", "w", encoding="utf-8") as f:
                f.write(code)
            self.log("✅ Code generated: generated_code.py")

            # Step 4: Validate Code
            self.log("\n[4/6] Validating code structure...")
            validation = validate_code_structure(code)
            self.results["code_validation"] = validation
            if validation.get("overall_score", 0) < 50:
                self.log("⚠️  Code validation score: {:.1f}/100".format(validation["overall_score"]))
            else:
                self.log("✅ Code structure validation passed")

            # Step 5: Environment Setup
            self.log("\n[5/6] Setting up environment...")
            requirements = generate_requirements(parsed, [framework, "numpy", "torchvision", "scikit-learn"])
            with open("requirements.txt", "w", encoding="utf-8") as f:
                f.write(requirements)
            self.log("✅ requirements.txt generated")

            dockerfile = generate_dockerfile(parsed)
            with open("Dockerfile", "w", encoding="utf-8") as f:
                f.write(dockerfile)
            self.log("✅ Dockerfile generated")

            setup_script = create_setup_script(parsed)
            with open("setup.py", "w", encoding="utf-8") as f:
                f.write(setup_script)
            self.log("✅ setup.py generated")

            dependency_check = check_dependency_conflicts(parsed)
            self.results["dependency_check"] = dependency_check
            self.log("✅ Dependency analysis completed")

            # Step 6: Test and Debug
            self.log("\n[6/6] Testing and debugging code...")
            test_cases = generate_test_cases_debug(code, parsed)
            with open("test_cases.py", "w", encoding="utf-8") as f:
                f.write(test_cases)
            self.log("✅ Test cases generated: test_cases.py")

            self.log("\n" + "=" * 60)
            self.log("Pipeline completed!")
            self.log("=" * 60)
            self.log("\nGenerated files:")
            self.log("  - generated_code.py: Main implementation code")
            self.log("  - requirements.txt: Python dependencies")
            self.log("  - Dockerfile: Container setup")
            self.log("  - setup.py: Package installation script")
            self.log("  - test_cases.py: Test cases for validation")

            return self.results

        except Exception as e:
            self.log(f"❌ Pipeline failed: {str(e)}", "ERROR")
            raise

    def run_debug_cycle(self, code_path="generated_code.py"):
        """Run a debug cycle with chain-of-thought reasoning"""
        try:
            self.log("\n" + "=" * 60)
            self.log("Starting Debug Cycle")
            self.log("=" * 60)

            # Load code
            with open(code_path, "r", encoding="utf-8") as f:
                code = f.read()

            self.log("\nAttempting to run code...")
            try:
                # Try to execute
                exec(code)
                self.log("✅ Code executed successfully")
                return {"success": True, "message": "Code runs without errors"}
            except Exception as e:
                self.log(f"❌ Code execution failed: {str(e)}", "ERROR")

                # Debug with chain-of-thought
                self.log("\nApplying chain-of-thought debugging...")
                debug_result = debug_code_with_cot(
                    code,
                    str(e),
                    self.results.get("parsed_info")
                )

                self.log(f"\nRoot Cause: {debug_result.get('root_cause', 'Unknown')}")
                self.log(f"Error Type: {debug_result.get('error_type', 'Unknown')}")

                if "corrected_code" in debug_result:
                    corrected_code = debug_result["corrected_code"]

                    # Save corrected code
                    with open("debugged_code.py", "w", encoding="utf-8") as f:
                        f.write(corrected_code)
                    self.log("✅ Debugged code saved: debugged_code.py")

                    # Try to run corrected code
                    self.log("\nTesting corrected code...")
                    try:
                        exec(corrected_code)
                        self.log("✅ Corrected code executed successfully")
                        self.results["debugged_code"] = corrected_code
                        return {
                            "success": True,
                            "message": "Code fixed and runs successfully",
                            "debug_result": debug_result
                        }
                    except Exception as debug_error:
                        self.log(f"❌ Still failing: {str(debug_error)}", "ERROR")
                        return {
                            "success": False,
                            "message": "Code still has errors after debugging",
                            "debug_result": debug_result,
                            "remaining_error": str(debug_error)
                        }
                else:
                    self.log("⚠️  Could not generate corrected code")
                    return {
                        "success": False,
                        "message": "Could not auto-fix the error",
                        "debug_result": debug_result
                    }

        except Exception as e:
            self.log(f"❌ Debug cycle failed: {str(e)}", "ERROR")
            raise

    def run_evaluation(self, code_path="debugged_code.py"):
        """Run evaluation phase"""
        try:
            self.log("\n" + "=" * 60)
            self.log("Starting Evaluation Phase")
            self.log("=" * 60)

            # Extract metrics from paper
            self.log("\nExtracting paper metrics...")
            paper_metrics = extract_paper_metrics(self.results.get("parsed_info", {}))
            self.results["paper_metrics"] = paper_metrics
            self.log("✅ Paper metrics extracted")

            # For now, we'll use placeholder metrics since we can't actually run the code
            # In a real scenario, you would:
            # 1. Run the code on test data
            # 2. Collect actual results
            # 3. Compare with paper metrics
            self.log("\nNote: Actual evaluation requires running the trained model")
            self.log("This would collect actual metrics and compare with paper")

            # Generate evaluation report template
            evaluation_result = {
                "status": "needs_actual_run",
                "paper_metrics": paper_metrics,
                "reproduction_metrics": {},  # Will be filled after actual run
                "analysis": "Evaluation requires running the code and collecting actual metrics",
                "next_steps": [
                    "Run the trained model on test data",
                    "Collect quantitative results",
                    "Compare with paper metrics",
                    "Generate deviation analysis"
                ]
            }

            self.results["evaluation"] = evaluation_result
            self.log("✅ Evaluation phase completed")

            return evaluation_result

        except Exception as e:
            self.log(f"❌ Evaluation failed: {str(e)}", "ERROR")
            raise

    def save_results(self, output_dir="results"):
        """Save all results to files"""
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)

        self.log(f"\nSaving results to {output_dir}/")

        # Save parsed info
        if "parsed_info" in self.results:
            with open(output_path / "parsed_info.json", "w", encoding="utf-8") as f:
                json.dump(self.results["parsed_info"], f, indent=2, ensure_ascii=False)
            self.log("  ✓ parsed_info.json")

        # Save results
        with open(output_path / "results.json", "w", encoding="utf-8") as f:
            json.dump(self.results, f, indent=2, ensure_ascii=False)
        self.log("  ✓ results.json")

        # Save logs
        with open(output_path / "pipeline_logs.json", "w", encoding="utf-8") as f:
            json.dump(self.logs, f, indent=2, ensure_ascii=False)
        self.log("  ✓ pipeline_logs.json")

        # Save code files
        if "generated_code" in self.results:
            with open(output_path / "generated_code.py", "w", encoding="utf-8") as f:
                f.write(self.results["generated_code"])
            self.log("  ✓ generated_code.py")

        if "debugged_code" in self.results:
            with open(output_path / "debugged_code.py", "w", encoding="utf-8") as f:
                f.write(self.results["debugged_code"])
            self.log("  ✓ debugged_code.py")

        self.log("\nAll results saved successfully!")

def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Multi-Agent Research Paper Reproduction System"
    )
    parser.add_argument(
        "--paper",
        type=str,
        default="sample_paper.txt",
        help="Path to paper file"
    )
    parser.add_argument(
        "--framework",
        type=str,
        default="pytorch",
        choices=["pytorch", "tensorflow"],
        help="ML framework to generate code for"
    )
    parser.add_argument(
        "--api-key",
        type=str,
        help="OpenAI API key (or set OPENAI_API_KEY environment variable)"
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Run debug cycle on generated code"
    )
    parser.add_argument(
        "--evaluate",
        action="store_true",
        help="Run evaluation phase"
    )
    parser.add_argument(
        "--output",
        type=str,
        default="results",
        help="Output directory for results"
    )

    args = parser.parse_args()

    # Initialize system
    system = MultiAgentResearchReproduction(api_key=args.api_key)

    # Run full pipeline
    results = system.run_pipeline(args.paper, framework=args.framework)

    # Run debug cycle if requested
    if args.debug:
        system.run_debug_cycle()

    # Run evaluation if requested
    if args.evaluate:
        system.run_evaluation()

    # Save results
    system.save_results(output_dir=args.output)

if __name__ == "__main__":
    main()
