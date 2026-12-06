"""Simulasi sederhana dua thread pada MyCodeReport."""

import threading


def tugas_thread(nama):
    print(f"{nama}: thread sedang berjalan.")


if __name__ == "__main__":
    thread_1 = threading.Thread(target=tugas_thread, args=("Thread 1",))
    thread_2 = threading.Thread(target=tugas_thread, args=("Thread 2",))

    thread_1.start()
    thread_2.start()

    thread_1.join()
    thread_2.join()

    print("Kedua thread telah selesai.")
