# Nemotron Parse on Modal

Serverless deployment of [NVIDIA Nemotron Parse v1.2](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-v1.2) on [Modal](https://modal.com). Serves the model via vLLM on an A10G GPU with auto-scaling, persistent weight caching, and proxy auth.

Parses document images into structured output: bounding boxes, region classes (Title, Text, Table, List-item, Picture, etc.), and markdown — including LaTeX table conversion.

<table><tr><td align="center"><img src="example_annotated.jpeg"></td><td>

`<!-- Page-header -->` <br> **CUDA C++ Programming Guide, Release 12.8** <br><br> `<!-- Table -->` <br> `| Thread Scope | Description |` <br> `| --- | --- |` <br> `| cuda::threadscope::threadscope_thread | Only the CUDA thread which initiated... |` <br> `| cuda::threadscope::threadscope_block | All or any CUDA threads within the same... |` <br><br> `<!-- Section-header -->` <br> **5.6. Compute Capability** <br><br> `<!-- Text -->` <br> The *compute capability* of a device is represented by a version number, also sometimes called its "SM version"... <br><br> See full output: [`example.md`](example.md)

</td></tr></table>

## Setup

```bash
git clone https://github.com/adriankpierce/nemotron-parse-serve.git
cd nemotron-parse-serve
pip install -r requirements.txt
modal setup
```

## Deploy

```bash
cp .env.example .env
modal deploy serve.py
```

The deploy output will print your endpoint URL. Add it to `.env` along with your Modal proxy auth credentials (generate these under **Settings > API Tokens** in the Modal dashboard):

```
NEMOTRON_URL=https://your-username--nemotron-parse-serve.modal.run
MODAL_KEY=wk-...
MODAL_SECRET=ws-...
```

## Usage

Send an image to the endpoint and save the raw model output:

```bash
python client.py example.jpeg               # -> example.txt
python client.py example.jpeg -o output.txt  # custom output path
python client.py example.jpeg -t markdown   # markdown only (faster, no bboxes)
```

Postprocess into structured JSON, markdown, and an annotated image with bounding boxes:

```bash
python postprocessing.py example.txt example.jpeg   # -> example.json, example.md, example_annotated.jpeg
```

Table format options: `markdown` (default), `HTML`, `latex` (via `--table-format`)

## Files

| File                  | Purpose                                             |
| --------------------- | --------------------------------------------------- |
| `serve.py`            | Modal app — vLLM server on A10G with proxy auth     |
| `client.py`           | Python client for the endpoint                      |
| `postprocessing.py`   | Bbox extraction, coordinate transform, text cleanup |
| `latex2html.py`       | LaTeX table to HTML/markdown conversion             |
| `Dockerfile`          | vLLM 0.14.1 base image with model dependencies      |
| `chat_template.jinja` | Required chat template for vLLM serving             |
