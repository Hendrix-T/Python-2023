#Multi Processing with multiprocessing module (mostly used for cpu bound programs)
import multiprocessing
import time


#It is the process of running mutliple multiple taks in parallel on different CPU cores and is simlar to Mthreading
#To efficiently utilize this aspect we must not exceed the cpu count of the device less we use more time to carry out tasks
# .cpu_count()  //returns the cpu count of our computer

#Creating Processes using the .Process() mthd
#When creating a new process, there is already a parent process running tasks thus the new process copies the module
#The if __name__ == '__main__' statement ensures that the child process can copy the module but not execute it
#Creating processes is simlar to creating threads but should be done under the if __name__ == '__main__'
def numbers(num):
    count = 0
    while count < num:
        count += 1
def main_f():
    #The aim is for the computer to count to 1B and so we divide this into multiple processes and use less time

    process_1 = multiprocessing.Process(target=numbers, args=(250000000,))  #creating child process 1
    process_2 = multiprocessing.Process(target=numbers, args=(250000000,))  #creating child process 2
    process_3 = multiprocessing.Process(target=numbers, args=(250000000,))  #creating child process 3
    process_4 = multiprocessing.Process(target=numbers, args=(250000000,))  #creating child process 4
    #We cannot exceed the cpu count child processes lest we cause the program to take longer time to execute

    process_1.start()    #initiate the process
    process_2.start()    #initiate the process
    process_3.start()    #initiate the process
    process_4.start()    #initiate the process

    process_1.join()  #main process will wait for child process to execeute first
    process_2.join()  #main process will wait for child process to execeute first
    process_3.join()  #main process will wait for child process to execeute first
    process_4.join()  #main process will wait for child process to execeute first

    #We can use the time.perf_counter() to calculates the the time taken execute the code since they all run on the mainThread
    print("This took",time.perf_counter(),"seconds to execute")
if __name__  == '__main__':   #helps the process to run tasks as a standalone without executing the current module
    main_f()






