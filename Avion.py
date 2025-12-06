import threading, time, random, datetime

second = datetime.datetime.now().second
random.seed(second)

class Avion(threading.Thread):               
    def __init__(self, id, retardo, numTimes, monitor):  
        threading.Thread.__init__(self)    
        self.__id        = int(id)
        self.__name      = "Avion_" + str(id)                      
        self.__retardo     = retardo
        self.__numTimes  = numTimes
        self.__num       = 0
        self.__monitor   = monitor
                                                   
    def run(self):
        time.sleep(self.__retardo * 5)
        
        for i in list(range(self.__numTimes)):
            print(f'+++ Avion {self.__name} solicita despegar')
            self.__monitor.despegarAvion(self.__id)
            print(f'+++ Avion {self.__name} ha despegado')
            time.sleep(random.uniform(0, self.__retardo))

            self.__num = self.__num + 1

        print('Finished thread Avion %s.' % (self.name))