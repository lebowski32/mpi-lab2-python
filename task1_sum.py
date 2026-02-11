"""
Лабораторна робота: Вправа 1
Паралельне обчислення суми чисел від 1 до 1000 з використанням MPI.
Кожен процес обчислює свою частину суми, результати збираються на Node 0.
"""

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

N = 1000

# Визначаємо діапазон для кожного процесу
chunk = N // size
start = rank * chunk + 1
end = (rank + 1) * chunk if rank != size - 1 else N

# Синхронізація перед початком вимірювання часу
comm.Barrier()
start_time = MPI.Wtime()

# Кожен процес обчислює свою частину суми
local_sum = sum(range(start, end + 1))
print(f"Node {rank}: sum({start}..{end}) = {local_sum}")

# Збираємо результати на Node 0
if rank != 0:
    comm.send(local_sum, dest=0, tag=0)
else:
    total_sum = local_sum
    for source in range(1, size):
        partial = comm.recv(source=source, tag=0)
        total_sum += partial

comm.Barrier()
end_time = MPI.Wtime()

if rank == 0:
    print(f"\nTotal sum (1..{N}) = {total_sum}")
    print(f"Expected: {N * (N + 1) // 2}")
    print(f"Execution Time: {end_time - start_time:.6f} seconds")
