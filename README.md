# Text-to-Image Generator

A simple web application that generates images from text prompts using Stable Diffusion and Gradio.


## Features

- Text-to-image generation using Stable Diffusion v1.5
- Adjustable number of inference steps
- Simple Gradio web interface
- Runs on Google Colab with GPU support


## Project structure
  '''
  ├── app.py              # Main application code
  ├── requirements.txt    # Python dependencies
  └── README.md           # This file
  '''

## Requirements

- Python 3.8+
- GPU recommended (especially on Colab)


## Notes

- The first generation may take longer as the model loads into memory
- Higher step counts produce better quality but take more time
- This project uses the runwayml/stable-diffusion-v1-5 model from Hugging Face


## Pre install

Google Colab (Recommended)

- Open a new [Google Colab](https://colab.research.google.com/) notebook
- Go to Runtime → Change runtime type and select GPU (T4)
- Upload app.py
- After installation and program execution click the public Gradio link that appears


## Install and run:

```bash
!pip install -r requirements.txt
!python app.py
'''
