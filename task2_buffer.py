"""
Лабораторна робота: Вправа 2
Збір буфера даних за схемою "Всі на Один" (Many-to-One).
Кожен процес (крім Node 0) створює буфер і відправляє його на Node 0.
"""

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

BUFFER_SIZE = 10

if rank != 0:
    # Кожен вузол створює буфер, заповнений своїм рангом
    buffer = [rank] * BUFFER_SIZE
    print(f"Node {rank}: sending buffer {buffer}")
    comm.send(buffer, dest=0, tag=0)
else:
    print(f"Node 0: waiting for buffers from {size - 1} nodes...\n")
    for source in range(1, size):
        buffer = comm.recv(source=source, tag=0)
        print(f"Received buffer from Node {source}: {buffer}")
    print("\nAll buffers received successfully.")
