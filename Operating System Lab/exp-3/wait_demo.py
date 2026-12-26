import os
import time

pid = os.fork()
 
if pid == 0:
    print("Child Process Started")
    print("Child PID:", os.getpid())
    time.sleep(2)
    print("Child Process Finished")
else:
    print("Parent Process Waiting")
    os.wait()
    print("Parent Process Resumed")
    print("Parent Process PID:", os.getpid())
