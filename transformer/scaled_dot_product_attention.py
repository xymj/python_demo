from torch import nn
from transformers import AutoConfig, AutoModel, AutoTokenizer
import os

# export HF_ENDPOINT="https://hf-mirror.com"
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'

#  huggingface-cli download --resume-download distilbert-base-uncased-finetuned-sst-2-english --local-dir distilbert/distilbert-base-uncased-finetuned-sst-2-english
# export HUGGINGFACE_HUB_CACHE="/Users/liujiangtao/.cache/huggingface/hub/"
os.environ['HUGGINGFACE_HUB_CACHE'] = '/Users/liujiangtao/.cache/huggingface/hub/'

model_ckpt = "bert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_ckpt)

text = "time flies like an arrow"
inputs = tokenizer(text, return_tensors="pt", add_special_tokens=False)
print(inputs.input_ids)

config = AutoConfig.from_pretrained(model_ckpt)
token_emb = nn.Embedding(config.vocab_size, config.hidden_size)
print(token_emb)

inputs_embeds = token_emb(inputs.input_ids)
print(inputs_embeds.size())