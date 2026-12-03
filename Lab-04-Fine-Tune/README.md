# Lab 04 – LLM Fine-Tuning

## Objective
Fine-tune a small language model for customer
service question answering using LoRA.

## Tools and Technologies
- Google Colab
- Python and PyTorch
- Hugging Face Transformers
- PEFT and LoRA
- TRL SFTTrainer

## Model
HuggingFaceTB/SmolLM2-360M-Instruct

## Dataset
A custom customer service dataset containing
30 question-and-answer pairs was created.

## Implementation
- Load the pretrained model and tokenizer.
- Create the customer service dataset.
- Evaluate the baseline model.
- Apply LoRA fine-tuning.
- Evaluate the fine-tuned model.
- Visualize training loss.
- Save the trained LoRA adapter.

## Training Results
The initial one-epoch training completed
15 training steps.

Training loss decreased from 3.387818
to 3.256725.

## Practical Evidence
The results folder contains screenshots,
a training loss graph and saved model files.

## Limitations
GPU availability was restricted. Therefore,
CPU-based LoRA was used instead of GPU-based
QLoRA.

The small dataset limited the model's ability
to produce accurate customer service answers.

## Future Improvements
- Use GPU-based QLoRA.
- Increase the training dataset.
- Improve training and evaluation.
- Test with unseen customer questions.

## Learning Outcomes
This lab developed practical knowledge of
parameter-efficient fine-tuning, dataset
preparation and language model evaluation.