"""
HunyuanVideo-1.5 Web Interface
A user-friendly Gradio interface for AI video generation.
"""

import os
import sys
import argparse
import subprocess
import time
from pathlib import Path
from datetime import datetime

import gradio as gr

# Configuration
DEFAULT_MODEL_PATH = "./models"
OUTPUT_DIR = "./outputs"
HUNYUAN_REPO = "./HunyuanVideo-1.5"

# Ensure directories exist
Path(OUTPUT_DIR).mkdir(exist_ok=True)
Path("inputs").mkdir(exist_ok=True)


class HunyuanVideoGenerator:
    """Wrapper class for HunyuanVideo-1.5 generation."""

    def __init__(self, low_vram=False, offload=True):
        self.low_vram = low_vram
        self.offload = offload
        self.model_loaded = False
        self.current_process = None

    def check_models(self):
        """Check if models are downloaded."""
        model_path = Path(DEFAULT_MODEL_PATH)
        if not model_path.exists() or not list(model_path.glob("*")):
            return False, "Models not found. Please download models first."
        return True, "Models ready."

    def generate_video(
        self,
        prompt: str,
        negative_prompt: str,
        mode: str,
        input_image: str,
        resolution: str,
        aspect_ratio: str,
        video_length: int,
        num_inference_steps: int,
        guidance_scale: float,
        seed: int,
        use_cfg_distill: bool,
        use_sparse_attn: bool,
        enable_sr: bool,
        progress=gr.Progress()
    ):
        """Generate video using HunyuanVideo-1.5."""

        if not prompt.strip():
            return None, "Error: Please enter a prompt."

        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(OUTPUT_DIR, f"video_{timestamp}.mp4")

        # Build command
        cmd = [
            sys.executable,
            os.path.join(HUNYUAN_REPO, "generate.py"),
            "--prompt", prompt,
            "--resolution", resolution.lower(),
            "--model_path", DEFAULT_MODEL_PATH,
            "--output_path", output_path,
            "--video_length", str(video_length),
            "--num_inference_steps", str(num_inference_steps),
            "--guidance_scale", str(guidance_scale),
            "--seed", str(seed) if seed >= 0 else str(int(time.time())),
            "--aspect_ratio", aspect_ratio,
        ]

        # Add negative prompt if provided
        if negative_prompt.strip():
            cmd.extend(["--negative_prompt", negative_prompt])

        # Add image for I2V mode
        if mode == "Image to Video" and input_image:
            cmd.extend(["--image_path", input_image])
        else:
            cmd.extend(["--image_path", "none"])

        # Add optimization flags
        if use_cfg_distill:
            cmd.extend(["--cfg_distilled", "true"])

        if use_sparse_attn:
            cmd.extend(["--sparse_attn", "true"])

        if enable_sr:
            cmd.extend(["--sr", "true"])
        else:
            cmd.extend(["--sr", "false"])

        # Memory optimization for low VRAM
        if self.low_vram or self.offload:
            cmd.extend(["--overlap_group_offloading", "true"])

        progress(0.1, desc="Starting generation...")

        try:
            # Run generation
            env = os.environ.copy()
            env["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True,max_split_size_mb:128"

            progress(0.2, desc="Model loading...")

            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                env=env,
                cwd=HUNYUAN_REPO
            )

            self.current_process = process
            output_lines = []

            # Monitor progress
            while True:
                line = process.stdout.readline()
                if not line and process.poll() is not None:
                    break
                if line:
                    output_lines.append(line.strip())
                    # Parse progress from output
                    if "step" in line.lower():
                        try:
                            # Try to extract step progress
                            parts = line.split()
                            for i, p in enumerate(parts):
                                if "step" in p.lower() and i + 1 < len(parts):
                                    step_info = parts[i + 1]
                                    if "/" in step_info:
                                        current, total = step_info.split("/")
                                        prog = 0.2 + 0.7 * (int(current) / int(total))
                                        progress(prog, desc=f"Generating... {step_info}")
                        except:
                            pass

            progress(0.95, desc="Finalizing video...")

            if process.returncode == 0 and os.path.exists(output_path):
                progress(1.0, desc="Complete!")
                return output_path, f"Video generated successfully!\nSaved to: {output_path}"
            else:
                error_msg = "\n".join(output_lines[-20:])  # Last 20 lines
                return None, f"Generation failed:\n{error_msg}"

        except Exception as e:
            return None, f"Error: {str(e)}"
        finally:
            self.current_process = None

    def cancel_generation(self):
        """Cancel ongoing generation."""
        if self.current_process:
            self.current_process.terminate()
            return "Generation cancelled."
        return "No generation in progress."


def download_models():
    """Download models from Hugging Face."""
    try:
        from huggingface_hub import snapshot_download

        model_id = "tencent/HunyuanVideo"
        snapshot_download(
            repo_id=model_id,
            local_dir=DEFAULT_MODEL_PATH,
            local_dir_use_symlinks=False
        )
        return "Models downloaded successfully!"
    except ImportError:
        return "Please install huggingface_hub: pip install huggingface_hub"
    except Exception as e:
        return f"Download failed: {str(e)}"


def create_ui(generator):
    """Create the Gradio interface."""

    with gr.Blocks(
        title="HunyuanVideo-1.5",
        theme=gr.themes.Soft(
            primary_hue="blue",
            secondary_hue="slate",
        ),
        css="""
        .main-title {
            text-align: center;
            margin-bottom: 1rem;
        }
        .generate-btn {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%) !important;
            border: none !important;
        }
        .output-video {
            min-height: 400px;
        }
        """
    ) as app:

        gr.Markdown(
            """
            # 🎬 HunyuanVideo-1.5 Web Interface
            ### Generate stunning AI videos from text or images
            """,
            elem_classes="main-title"
        )

        with gr.Row():
            # Left column - Inputs
            with gr.Column(scale=1):

                with gr.Tab("Generation"):
                    mode = gr.Radio(
                        choices=["Text to Video", "Image to Video"],
                        value="Text to Video",
                        label="Generation Mode"
                    )

                    prompt = gr.Textbox(
                        label="Prompt",
                        placeholder="Describe the video you want to generate...",
                        lines=4,
                        max_lines=8
                    )

                    negative_prompt = gr.Textbox(
                        label="Negative Prompt (Optional)",
                        placeholder="What to avoid in the video...",
                        lines=2
                    )

                    input_image = gr.Image(
                        label="Input Image (for Image to Video)",
                        type="filepath",
                        visible=False
                    )

                    # Toggle image input visibility
                    mode.change(
                        fn=lambda m: gr.update(visible=m == "Image to Video"),
                        inputs=[mode],
                        outputs=[input_image]
                    )

                with gr.Tab("Settings"):
                    with gr.Row():
                        resolution = gr.Dropdown(
                            choices=["480p", "720p"],
                            value="480p",
                            label="Resolution"
                        )
                        aspect_ratio = gr.Dropdown(
                            choices=["16:9", "9:16", "4:3", "3:4", "1:1"],
                            value="16:9",
                            label="Aspect Ratio"
                        )

                    video_length = gr.Slider(
                        minimum=17,
                        maximum=129,
                        value=65,
                        step=8,
                        label="Video Length (frames)",
                        info="17=~0.7s, 65=~2.7s, 129=~5.4s at 24fps"
                    )

                    num_inference_steps = gr.Slider(
                        minimum=10,
                        maximum=100,
                        value=50,
                        step=5,
                        label="Inference Steps",
                        info="More steps = better quality but slower"
                    )

                    guidance_scale = gr.Slider(
                        minimum=1.0,
                        maximum=15.0,
                        value=7.5,
                        step=0.5,
                        label="Guidance Scale",
                        info="How closely to follow the prompt"
                    )

                    seed = gr.Number(
                        value=-1,
                        label="Seed",
                        info="-1 for random seed"
                    )

                with gr.Tab("Optimizations"):
                    use_cfg_distill = gr.Checkbox(
                        label="CFG Distillation (2x Faster)",
                        value=False,
                        info="Use distilled model for faster generation"
                    )

                    use_sparse_attn = gr.Checkbox(
                        label="Sparse Attention",
                        value=False,
                        info="Reduce memory usage with sparse attention"
                    )

                    enable_sr = gr.Checkbox(
                        label="Super Resolution",
                        value=True,
                        info="Upscale output for better quality"
                    )

                with gr.Row():
                    generate_btn = gr.Button(
                        "🎬 Generate Video",
                        variant="primary",
                        elem_classes="generate-btn",
                        size="lg"
                    )
                    cancel_btn = gr.Button(
                        "❌ Cancel",
                        variant="stop"
                    )

            # Right column - Output
            with gr.Column(scale=1):
                output_video = gr.Video(
                    label="Generated Video",
                    elem_classes="output-video"
                )
                output_status = gr.Textbox(
                    label="Status",
                    lines=3,
                    interactive=False
                )

                with gr.Accordion("Model Management", open=False):
                    model_status = gr.Textbox(
                        label="Model Status",
                        value="Click 'Check Models' to verify",
                        interactive=False
                    )
                    with gr.Row():
                        check_models_btn = gr.Button("🔍 Check Models")
                        download_models_btn = gr.Button("📥 Download Models")

                    check_models_btn.click(
                        fn=lambda: generator.check_models(),
                        outputs=[model_status]
                    )
                    download_models_btn.click(
                        fn=download_models,
                        outputs=[model_status]
                    )

        # Example prompts
        gr.Markdown("### 💡 Example Prompts")
        gr.Examples(
            examples=[
                ["A serene lake at sunset with gentle ripples, mountains in the background, golden hour lighting, cinematic quality"],
                ["A futuristic cityscape at night with flying cars and neon lights, cyberpunk style, rain reflections"],
                ["A cute corgi puppy running through a field of flowers in slow motion, sunny day, shallow depth of field"],
                ["An astronaut floating in space with Earth in the background, stars twinkling, peaceful atmosphere"],
                ["A magical forest with glowing mushrooms and fireflies, fantasy style, soft ethereal lighting"],
            ],
            inputs=[prompt],
            label=""
        )

        # Connect generation
        generate_btn.click(
            fn=generator.generate_video,
            inputs=[
                prompt,
                negative_prompt,
                mode,
                input_image,
                resolution,
                aspect_ratio,
                video_length,
                num_inference_steps,
                guidance_scale,
                seed,
                use_cfg_distill,
                use_sparse_attn,
                enable_sr
            ],
            outputs=[output_video, output_status]
        )

        cancel_btn.click(
            fn=generator.cancel_generation,
            outputs=[output_status]
        )

        # Footer
        gr.Markdown(
            """
            ---
            **HunyuanVideo-1.5** by Tencent | Web Interface Enhancement

            [GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) |
            [Model Card](https://huggingface.co/tencent/HunyuanVideo)
            """
        )

    return app


def main():
    parser = argparse.ArgumentParser(description="HunyuanVideo-1.5 Web Interface")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Host to bind to")
    parser.add_argument("--port", type=int, default=7860, help="Port to bind to")
    parser.add_argument("--share", action="store_true", help="Create public link")
    parser.add_argument("--low-vram", type=str, default="false", help="Enable low VRAM mode")
    parser.add_argument("--offload", type=str, default="true", help="Enable model offloading")
    args = parser.parse_args()

    low_vram = args.low_vram.lower() == "true"
    offload = args.offload.lower() == "true"

    print("=" * 50)
    print("  HunyuanVideo-1.5 Web Interface")
    print("=" * 50)
    print(f"  Low VRAM Mode: {low_vram}")
    print(f"  Model Offload: {offload}")
    print("=" * 50)

    generator = HunyuanVideoGenerator(low_vram=low_vram, offload=offload)
    app = create_ui(generator)

    app.launch(
        server_name=args.host,
        server_port=args.port,
        share=args.share,
        inbrowser=True
    )


if __name__ == "__main__":
    main()
