import os
 
print("Parent Process")
print("Parent PID:", os.getpid())
 
pid = os.fork()
 
if pid == 0:
    print("Child Process")
    print("Child PID:", os.getpid())
    print("Parent PID:", os.getppid())
else:
    print("Child PID:", pid)
