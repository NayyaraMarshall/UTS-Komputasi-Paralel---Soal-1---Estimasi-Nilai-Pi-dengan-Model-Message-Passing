from mpi4py import MPI
import time

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if rank == 0:
    n = 1000000
else:
    n = None
e
n = comm.bcast(n, root=0)

h = 1.0 / n
local_sum = 0.0

comm.Barrier()
start = time.time()

for i in range(rank + 1, n + 1, size):
    x = h * (i - 0.5)
    local_sum += 4.0 / (1.0 + x * x)

local_pi = h * local_sum

pi = comm.reduce(local_pi, op=MPI.SUM, root=0)

comm.Barrier()
end = time.time()

if rank == 0:
    execution_time = end - start
    print(f"{size},{execution_time:.6f},{pi}")

