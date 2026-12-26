import psutil
import platform
print("processor",platform.processor)
print("Architecture:",platform.machine)
print("physical cores :",psutil.cpu_count(logical=False))
print("Logical cores :",psutil.cpu_count(logical=True))


RAM= psutil.virtual_memory()

print("total RAM:",RAM.total/(1024*1024*1024),"GB")

HDD=psutil.disk_usage("/")

print("Total Disk size:",HDD.total/(1024*1024*1024),"GB")
print("Used Disk size:",HDD.used/(1024*1024*1024),"GB")
print("free Disk size:",HDD.free/(1024*1024*1024),"GB")