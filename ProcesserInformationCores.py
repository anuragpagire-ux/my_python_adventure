import psutil
import platform
print("processor",platform.processor)
print("Architecture:",platform.machine)
print("physical cores :",psutil.cpu_count(logical=False))
print("Logical cores :",psutil.cpu_count(logical=True))