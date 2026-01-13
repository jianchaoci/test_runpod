import time
import runpod

def handler(job):
    print(f"Job {job['id']} started")
    print("Start") # User request: "print start"
    
    # Simulate processing
    time.sleep(15) # User request: "sleep 15s"
    
    print("End") # User request: "end"
    
    return {
        "status": "success",
        "message": "Processed for 15 seconds"
    }

if __name__ == '__main__':
    runpod.serverless.start({"handler": handler})
