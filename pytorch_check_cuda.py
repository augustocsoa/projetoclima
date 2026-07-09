import torch

print('torch.cuda.is_available:', torch.cuda.is_available())
print('torch.cuda.device_count:', torch.cuda.device_count())
print()

torch_cuda_current_device = torch.cuda.current_device()
print('torch.cuda.current_device:', torch.cuda.current_device())
print('torch.cuda.device_address:', torch.cuda.device(torch_cuda_current_device))

print('Device name:', torch.cuda.get_device_name(torch_cuda_current_device))
print('Memory Usage:')
print('  Allocated:', round(torch.cuda.memory_allocated(0)/1024**3,1), 'GB')
print('  Cached:   ', round(torch.cuda.memory_reserved(0)/1024**3,1), 'GB')

# setting device on GPU if available, else CPU
#device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
#print('Using device:', device)
#print()

#Additional Info when using cuda
#if device.type == 'cuda':
#    print(torch.cuda.get_device_name(0))
#    print('Memory Usage:')
#    print('Allocated:', round(torch.cuda.memory_allocated(0)/1024**3,1), 'GB')
#    print('Cached:   ', round(torch.cuda.memory_reserved(0)/1024**3,1), 'GB')

exit(0)
