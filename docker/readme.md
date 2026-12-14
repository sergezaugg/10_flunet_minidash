# Docker - Build and Usage 

* Docker command below are to build and use this specific repo and not generally valid for any Docker project
* Install **Docker Desktop** from https://docs.docker.com/   
* Go to root-dir of this repo (relative paths used during build)

## 1. Build image 
```
docker build --no-cache -t flunet-minidash:v0.0.0 -f docker/v2/Dockerfile .
docker build            -t flunet-minidash:v0.0.0 -f docker/v2/Dockerfile .
```

## 2. Usage 

### 2.1 start as a standalone container
```
docker run -d -p 50112:8501 -e DEPLOY_MODE="direct" -e CODE="123" flunet-minidash:v0.0.0
# -e CODE : facultative for access to refresh button
```

http://localhost:50112  


### 2.2 start container fed by [dedicated data service](https://github.com/sergezaugg/10_flunet_data_service) 
```
docker volume create flunet_data    
docker run -d -v flunet_data:/data flunet-preproc:v0.0.0     
docker run -d -p 50113:8501 -e DEPLOY_MODE="data-service" -v flunet_data:/data  flunet-minidash:v0.0.0
```

http://localhost:50113  
