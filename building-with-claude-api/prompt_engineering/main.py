
from PromptEvaluator import PromptEvaluator
from prompting import run_prompt

def main():
    evaluator = PromptEvaluator(max_concurrent_tasks=3)

    evaluator.generate_dataset(
        task_description="Write a compact, concise 1 day meal plan for a single athlete",
        prompt_inputs_spec={
            "height": "Athlete's height in cm",
            "weight": "Athlete's weight in kg", 
            "goal": "Goal of the athlete",
            "restrictions": "Dietary restrictions of the athlete"
        },
        output_file="dataset.json",
        num_cases=3,
    )

    evaluator.run_evaluation(
        run_prompt_function=run_prompt, 
        dataset_file="dataset.json",
        extra_criteria="""
            The output should include:
            - Daily caloric total
            - Macronutrient breakdown
            - Meals with exact foods, portions, and timing
        """
    )


if __name__ == "__main__":
    main()