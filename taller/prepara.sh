#!/bin/bash
# Deja listas las voces y el lector que revisa la pronunciacion (todo gratis, desde GitHub y npm)
set -e
export PULPI_BASE=${PULPI_BASE:-/home/claude/pulpi}; mkdir -p $PULPI_BASE/voz; cd $PULPI_BASE
U=https://github.com/k2-fsa/sherpa-onnx/releases/download
for v in vits-piper-es_MX-claude-high vits-piper-es_MX-ald-medium vits-piper-en_US-ljspeech-high; do [ -d voz/$v ] || curl -sSL $U/tts-models/$v.tar.bz2 | tar xj -C voz; done
[ -d sherpa-onnx-whisper-base ] || curl -sSL $U/asr-models/sherpa-onnx-whisper-base.tar.bz2 | tar xj
pip install --break-system-packages -q piper-tts sherpa-onnx cairocffi numpy pillow fonttools brotli
npm init -y >/dev/null; npm i @fontsource/lilita-one >/dev/null 2>&1
python3 -c "
from fontTools.ttLib import TTFont
f=TTFont('node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2');f.flavor=None;f.save('/usr/share/fonts/lilita.ttf')"
fc-cache -f; echo listo
