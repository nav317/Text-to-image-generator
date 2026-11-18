import torch
from diffusers import StableDiffusionPipeline
import gradio as gr
import random  # just in case

# loading the model... this takes forever sometimes
print("Loading model wait a sec...")

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
)

# move to gpu if we have it (colab usually does)
if torch.cuda.is_available():
    pipe = pipe.to("cuda")
    print("Gpu available")
else:
    print("No gpu")

# this is the function that makes the image
def make_image(prompt, steps=20):
    # steps is how many times it thinks or something
    if prompt == "" or prompt is None:
        return None  # empty prompt bad
    
    # sometimes i add random stuff for fun
    # prompt = prompt + " " + random.choice(["high quality", "detailed", ""])
    
    print("Generating for:", prompt)
    
    image = pipe(
        prompt,
        num_inference_steps=int(steps),
        guidance_scale=7.5
    ).images[0]
    
    return image

# the interface part
# i made it super simple

demo = gr.Interface(
    fn=make_image,
    inputs=[
        gr.Textbox(label="Type what you want here", placeholder="A cat wearing sunglasses"),
        gr.Slider(minimum=10, maximum=50, value=20, step=1, label="Steps (more = better but slower) Default: 20")
    ],
    outputs=gr.Image(label="The picture"),
    title="My cool image maker",
    description="Just type something and wait. It uses stable diffusion"
)

# launch it
# share=True gives you a public link that lasts a while
demo.launch(share=True, debug=True)

print("if it worked you should see a link above")