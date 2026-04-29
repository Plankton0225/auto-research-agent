from core.llm import ask_llm
import json
import traceback

def debug_code_with_cot(code, error, parsed_info=None):
    """Debug code using chain-of-thought reasoning"""
    prompt = f"""You are an expert Python debugger with deep knowledge of machine learning frameworks.

Issue: Code execution failed with the following error:
{error}

Code:
{code}

Research Context (if available):
{parsed_info or "No specific research context"}

Tasks:
1. **Analyze the error:**
   - Identify the root cause of the error
   - Determine which line of code triggered it
   - Understand why this error occurred

2. **Diagnose potential issues:**
   - Check for common mistakes (missing imports, wrong variable names, incorrect shapes)
   - Identify type mismatches
   - Check for uninitialized variables
   - Look for dimension/shape issues in ML code
   - Check for missing parameters or arguments

3. **Formulate debugging steps:**
   - List specific steps to reproduce the issue
   - Identify which part of the code is most likely the problem
   - Consider edge cases and assumptions

4. **Fix the code:**
   - Provide corrected code with minimal changes
   - Add comments explaining the fix
   - Include defensive programming (error handling, checks)

Return as structured JSON:
{{
  "root_cause": "...",
  "error_type": "...",
  "analysis": "...",
  "diagnosed_issues": [
    {{
      "issue_type": "...",
      "description": "...",
      "location": "...",
      "impact": "high/medium/low"
    }}
  ],
  "debugging_steps": ["Step 1...", "Step 2..."],
  "solution": "...",
  "corrected_code": "...",
  "explanation": "...",
  "prevention_tips": ["Tip 1", "Tip 2"]
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        result = json.loads(content)
        if "corrected_code" in result and result["corrected_code"]:
            return result
        else:
            # Fallback: return raw response
            return {"raw_response": content}
    except:
        return {"raw_content": content}

def debug_ml_specific_issue(code, error, parsed_info=None, framework="pytorch"):
    """Debug machine learning specific issues (tensor shapes, dtype, etc.)"""
    prompt = f"""You are an expert in {framework.upper()} debugging.

Issue: Code execution failed with the following error:
{error}

Code:
{code}

Research Context:
{parsed_info or "No specific research context"}

Framework: {framework.upper()}

Tasks:
1. **Analyze the ML-specific error:**
   - Check tensor dimensions/shapes
   - Identify dtype mismatches
   - Check device issues (CPU/GPU)
   - Verify model state (training/eval mode)
   - Check for missing or incorrect initialization

2. **Identify the root cause:**
   - Which tensor operation failed?
   - What's the expected vs actual shape/dtype?
   - Is there a model state issue?

3. **Fix the code:**
   - Correct the specific issue
   - Add shape checks or assertions
   - Ensure proper device handling
   - Verify model state

Return as structured JSON:
{{
  "error_type": "tensor_shape/mismatch/device/dtype/etc.",
  "expected_shape": "...",
  "actual_shape": "...",
  "root_cause": "...",
  "fix": "...",
  "corrected_code": "...",
  "additional_checks": ["Check 1", "Check 2"]
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        result = json.loads(content)
        if "corrected_code" in result and result["corrected_code"]:
            return result
        else:
            return {"raw_response": content}
    except:
        return {"raw_content": content}

def generate_test_cases(code, parsed_info):
    """Generate test cases to validate the code"""
    prompt = f"""Generate test cases for the following code.

Code:
{code}

Research Context:
{parsed_info or "No specific research context"}

Tasks:
1. Generate unit tests for the code
2. Include test cases for:
   - Normal operation
   - Edge cases
   - Error handling
3. Provide pytest-style test functions
4. Include test data where applicable

Return as a complete pytest test module."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()

def validate_code_structure(code):
    """Validate the structure and best practices of the code"""
    prompt = f"""Validate the following Python code for best practices and correctness.

Code:
{code}

Check for:
1. Code style and readability
2. Missing error handling
3. Potential bugs
4. Security issues
5. Performance concerns
6. Best practices compliance

Return as structured JSON:
{{
  "overall_score": number (0-100),
  "issues": [
    {{
      "severity": "high/medium/low",
      "type": "...",
      "location": "...",
      "description": "...",
      "suggestion": "..."
    }}
  ],
  "strengths": ["Strength 1", "Strength 2"],
  "recommendations": ["Recommendation 1", "Recommendation 2"]
}}"""

    content = ask_llm(prompt, model="gpt-4o-mini")
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def refactor_code(code, issues):
    """Refactor code based on identified issues"""
    prompt = f"""Refactor the following code to address the following issues.

Code:
{code}

Issues to address:
{json.dumps(issues, indent=2, ensure_ascii=False)}

Requirements:
1. Fix all listed issues
2. Maintain code functionality
3. Improve code quality
4. Add appropriate comments
5. Follow Python best practices

Return the refactored code."""

    content = ask_llm(prompt, model="gpt-4o-mini")
    return content.strip()
