\# Lab 03 – Developing a Tiny Transformer Language Model



\## Objective

Develop and train a small Transformer-based language model for next-character prediction and story generation.



\## Tools and Technologies

\- Python

\- PyTorch

\- Google Colab

\- NVIDIA Tesla T4 GPU

\- Hugging Face TinyStories Dataset

\- Matplotlib



\## Implementation

\- Dataset loading and preprocessing

\- Character-level tokenization

\- Training and validation data preparation

\- Transformer model development

\- GPU-based model training

\- Training and validation loss visualization

\- Perplexity evaluation

\- Story generation and temperature experiments

\- Trained model saving



\## Results

The Tiny Transformer model was trained using a Tesla T4 GPU. Training and validation losses decreased during training, demonstrating that the model learned character-level patterns.



\## Practical Files

\- \[Jupyter Notebook](notebooks/Lab\_03\_Tiny\_Transformer.ipynb)

\- \[Training Loss Graph](results/training\_loss.png)

\- \[Trained Model](results/tiny\_transformer\_model.pth)



\## Limitations

The generated stories have limited coherence due to the small dataset, model size and number of training iterations.



\## Future Improvements

\- Increase the training dataset size.

\- Experiment with different Transformer configurations.

\- Increase training iterations.

\- Improve generated story quality.



\## Learning Outcomes

This practical developed an understanding of Transformer architectures, tokenization, attention mechanisms, GPU-based training and language model evaluation.



\## Model Settings Experiment



The Transformer depth was increased from 2 to 4 layers.



| Metric | Baseline | Experiment |

|---|---:|---:|

| Layers | 2 | 4 |

| Parameters | 80843 | 147787 |

| Training Loss | 2.1792 | 2.1537 |

| Validation Loss | 2.1921 | 2.1328 |

| Perplexity | 8.9536 | 8.4388 |

| Device | GPU | CPU |



The four-layer model achieved lower validation loss

and perplexity. However, story coherence remained

limited. The experiment used CPU due to GPU usage

limits. Different execution conditions limit the

fairness of the comparison.

