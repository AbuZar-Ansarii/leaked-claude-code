# web Crawl4 AI Docker Setup
Run Crawl4AI using Docker

## Commands
clone the crawl4 AI repo
```
git clone https://github.com/unclecode/crawl4ai.git
cd crawl4ai
```
## build image
```
# Build for your current architecture
docker buildx build -t crawl4ai-local:latest --load .
```
## Run image locally
```
docker run -d \
  -p 11235:11235 \
  --name crawl4ai-local \
  --shm-size=1g \
  crawl4ai-local:latest
```

## Web Dashboard Playground Url 
```
http://localhost:11235/dashboard
```
## Run Usig Docker Pulling
```
docker pull unclecode/crawl4ai:latest
docker run -d -p 11235:11235 --name crawl4ai --shm-size=1g unclecode/crawl4ai:latest
```




