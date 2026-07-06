import os
import csv
import matplotlib.pyplot as plt
import math
from datetime import datetime

folder = "c:/Users/rg079/OneDrive/Desktop/python practice/Data of chemical kinetics simulator for different order"
os.makedirs(folder, exist_ok=True)

while True:
    
    
    print("select order of a reaction \n first order: n=1 \n second order: n=2 \n zeroth order: n=0")
    n = int(input("enter order of a reaction:"))

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if n == 0:
        order_name = "zero_order_results.csv"
        
    elif n == 1:
        order_name = "first_order_results.csv"
        
    elif n == 2:
        order_name = "second_order_results.csv"
        
    else:
        print("invalid order")
        exit()
        

    csv_name = f"{order_name}_results_{timestamp}.csv"
    graph_name = f"{order_name}_graph_{timestamp}.png"

    csv_path = os.path.join(folder, csv_name)
    graph_path = os.path.join(folder, graph_name)


    def graph(X, C, time_used, n, graph_path):
        plt.figure(figsize=(8,8))
        
        # first - graph of conversion and time
        plt.subplot(1,2,1)
        plt.plot(time_used, X, marker = "o", label ="conversion")
        plt.xlabel("time (s)")
        plt.ylabel("conversion")
        plt.title(f"conversion vs time for: ({n}) order reaction")
        plt.grid()
        plt.legend()
        
        # second - graph of concentration and time graph
        plt.subplot(1,2,2)
        plt.plot(time_used, C, marker = "o", label ="concentration")
        plt.xlabel("time")
        plt.ylabel("concentration (mol L^-1)")
        plt.title(f"concentration vs time for: ({n}) order reaction")
        plt.grid()
        plt.legend()
        
        plt.tight_layout()
        plt.savefig(graph_path, dpi=300, bbox_inches="tight")
        plt.show()
        

    ci = float(input("enter initial concentration (mol L^-1): "))
    if ci <= 0:
        print("invalid input, as initial concentration can not be negative or zero")
        exit()

    if n == 0:
        k_unit = "mol L^-1 s^-1"
        
    elif n == 1:
        k_unit = "s^-1"
        
    elif n == 2:
        k_unit = "L mol^-1 s^-1"
        
    else:
        print("invalid order")
        exit()
        
    k = float(input("enter rate constant: "))
    if k <= 0:
        print("invalid rate constant")
        exit()
        
    print("rate constant is:",k, k_unit)

    def calc():
        X = []
        C = []
        time_used = []
        
        for t in range(0, 1000, 5):
            if n == 0:
                c = ci-k*t
                x = (k*t)/ci
                t_half = ci/(2*k)

                
                if c <= 0:
                    t_complete = ci/k
                    c = 0
                    x = 1
                    t = t_complete
                    
                    C.append(c)
                    X.append(x)
                    time_used.append(t)
                    print("reacction has completed at t(s):", t_complete)
                    break
                    
                
            elif n == 1:
                c = ci*math.exp(-k*t)
                x = 1-math.exp(-k*t)
                t_half = math.log(2)/k
                
            elif n == 2:
                c = ci/(1+ci*k*t)
                x = k*ci*t/(1+k*ci*t)
                t_half = 1/(k*ci)
                
            print("t:",t , "C:",c , "X:",x)
            
            C.append(c)
            X.append(x)
            time_used.append(t)
            
            if (n == 1 or n == 2 ) and c <= 0.01*ci:
                print("reaction has completed approx 99%")
                break
            
        print("time", time_used)
        print("Concentration(mol L^-1)", C)
        print("Conversion", X)
        print("half life of reaction is:", t_half)
        
        return X, C, time_used, n, t_half

    X, C, time_used, n, t_half = calc()


    with open(csv_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["order of reaction", n])
        writer.writerow(["Rate constant of a reaction", k, k_unit])
        writer.writerow(["Half life of reaction (s)", t_half])

        writer.writerow(["Time (s)", "Concentration (mol L^-1)", "Conversion"])

        for i in range(len(time_used)):
            writer.writerow([time_used[i], C[i], X[i]])

    print("Results saved to:", csv_path)

    graph(X, C, time_used, n, graph_path)
    print("graph save to:", graph_path)


    again = input("Do you want to run the simulation again?, (yes / no)")
    if again.lower() != "yes":
        print("program ended")
        break 