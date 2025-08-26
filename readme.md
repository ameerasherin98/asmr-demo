# 🎤 Real-Time Accent Reduction Transcription

## Overview
This project provides a **real-time speech-to-text (STT) service** with **accent reduction**, built for seamless integration into Django applications.  

It is designed for:
- **WebRTC / WebSocket streaming** from browsers or call-center apps  
- **Concurrent call handling** with low latency  
- **Clean, normalized transcripts** across global accents  

The system is built on:
- **[Faster-Whisper](https://github.com/guillaumekln/faster-whisper)** → accurate, multilingual, open-source ASR  
- **FastAPI WebSockets** → async, scalable, low-latency backend  
- **Dockerized microservice** → portable, production-ready  

---

## 🚀 Features
- Real-time audio streaming over **WebRTC or WebSockets**  
- Accent reduction via **Whisper-based ASR**  
- Sub-second transcription latency  
- Works alongside **Django backends** (transcript storage, dashboards, compliance)  
- Fully containerized → deploy anywhere (Docker, Kubernetes, cloud, on-prem)  

---

## 📦 Installation

Clone the repo and start services:
```bash
git clone <repo-url>
cd asr-demo
docker compose build
docker compose up
```
The ASR service will run at:

```bash
http://localhost:9000
```