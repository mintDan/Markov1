import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import os

if __name__ == "__main__":
    os.system("cls")

    print("=============================")


    print("==== P TEST =====")
    P3 = np.array([[1,2,3],[4,5,6],[7,8,9]])
    print(P3)
    print(P3[0,0])
    print(P3[0,1])
    print(P3[0,2])
    print(P3[1,0])
    print(P3[2,0])



    #chrome-extension://efaidnbmnnnibpcajpcglclefindmkaj/https://galton.uchicago.edu/~lalley/Courses/312/MarkovChains.pdf
    #Transition Probability Matrix P

    P = np.array([[0.1,0.90],[0.4,0.6]])

    #P3 = np.array([[0.1,0.1,0.1],[0.1,0.1,0.1],[0.8,0.8,0.8]])
    #P3 = np.array([[0.9,0.09,0.01],[0.9,0.09,0.01],[0.9,0.09,0.01]])

    P3 = np.array([[0.98,0.1,0],[0.02,0.7,0.05],[0,0.2,0.95]])

    #P3 = P3.T


    print(P3)

    N = 1000000
    S = np.zeros(N)


    def P_rowsum_2states(S,P):    
        for k in range(N-1):
            
            RNG = np.random.uniform(0,1)
            
            
            
            if S[k] == 0:
                #We are state 0, going into state 0 or state 1 based on P[0,0] and P[0,1] probabilities
                #Draw a random number RNG, if RNG <= P[0,0] then S[k+1] = 0 else S[k+1] = 1
                if RNG <= P[0,0]:
                    S[k+1] = 0
                else:
                    S[k+1] = 1
                    
            #We are in state 1        
            elif S[k] == 1:
                
                if RNG <= P[1,0]:
                    S[k+1] = 0
                else:
                    S[k+1] = 1
        
        return S 
    #S = P_rowsum_2states(S,P)
    #print(S[0:100])



    def P_colsum_3states(S,P):    
        for k in range(N-1):
            
            RNG = np.random.uniform(0,1)
            
            
            
            if S[k] == 0:
                #We are state 0, going into state 0 or state 1 based on P[0,0] and P[0,1] probabilities
                #Draw a random number RNG, if RNG <= P[0,0] then S[k+1] = 0 else S[k+1] = 1
                if RNG <= P[0,0]:
                    S[k+1] = 0
                elif RNG > P[0,0] and RNG <= P[0,0]+P[1,0]:

                    S[k+1] = 1
                else:
                    S[k+1] = 2
                    
            #We are in state 1        
            elif S[k] == 1:
                
                if RNG <= P[0,1]:
                    S[k+1] = 0
                elif RNG > P[0,1] and RNG <= P[0,1]+P[1,1]:

                    S[k+1] = 1
                else:
                    S[k+1] = 2
            elif S[k] == 2:
                if RNG <= P[0,2]:
                    S[k+1] = 0
                elif RNG > P[0,2] and RNG <= P[0,2]+P[1,2]:

                    S[k+1] = 1
                else:
                    S[k+1] = 2
        return S
        
        

    def P_colsum_3states_v2(S,P):    
        for k in range(N-1):
            
            RNG = np.random.uniform(0,1)
            
            
            
            if S[k] == 0:
                #We are state 0, going into state 0 or state 1 based on P[0,0] and P[0,1] probabilities
                #Draw a random number RNG, if RNG <= P[0,0] then S[k+1] = 0 else S[k+1] = 1
                if RNG <= P[0,0]:
                    S[k+1] = 0
                elif RNG > P[0,0] and RNG <= P[0,0]+P[0,1]:

                    S[k+1] = 1
                else:
                    S[k+1] = 2
                    
            #We are in state 1        
            elif S[k] == 1:
                
                if RNG <= P[1,0]:
                    S[k+1] = 0
                elif RNG > P[1,0] and RNG <= P[1,0]+P[1,1]:

                    S[k+1] = 1
                else:
                    S[k+1] = 2
            elif S[k] == 2:
                if RNG <= P[2,0]:
                    S[k+1] = 0
                elif RNG > P[2,0] and RNG <= P[2,0]+P[2,1]:

                    S[k+1] = 1
                else:
                    S[k+1] = 2
        return S    

    S = P_colsum_3states(S,P3)
    #S = P_colsum_3states_v2(S,P3)
    print("S simulation")
    print(S[0:200])


    xline = np.array([i for i in range(N)])
    indx0 = S[:200] == 0
    indx1 = S[:200] == 1
    indx2 = S[:200] == 2
    print("INDEXES")
    print(indx0)
    print(indx1)
    print(indx2)
    fig,ax = plt.subplots()
    plt.title("Simulation of Markov model with 3 states C$_0$,C$_1$,O")
    plt.plot(S[:500])
    #plt.plot(xline[:200][indx0],S[:200][indx0])
    #plt.plot(xline[:200][indx1],S[:200][indx1])
    #plt.plot(xline[:200][indx2],S[:200][indx2])
    plt.xlabel("t")
    plt.ylabel("state")
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_ylim([0,3])
    plt.savefig("3statesimulation.png")
    plt.show()



    def SeqLength(S,Nstates):
        
        curr_state = S[0]
        curr_run = 0
        S_seq_length = np.zeros((Nstates,SeqN))
        for k in range(N-1):
            if S[k+1] != curr_state:
                
                #print(curr_state,curr_run)
                S_seq_length[int(curr_state),curr_run] += 1
                curr_state = S[k+1]
                curr_run = 0
            else:
                curr_run += 1
        
        return S_seq_length


    SeqN = 1000
    """S0_seq_length = np.zeros(SeqN)
    for kseq in range(1,SeqN+1):
        
        runlength = 0
        for k in range(N):
            if S[k] == 0:
                runlength += 1
            else:
                
                if runlength != 0 and runlength == kseq:
                    S0_seq_length[kseq-1] += 1
                runlength = 0
            


    S1_seq_length = np.zeros(SeqN)
    for kseq in range(1,SeqN+1):
        
        runlength = 0
        for k in range(N):
            if S[k] == 1:
                runlength += 1
            else:
                
                if runlength != 0 and runlength == kseq:
                    S1_seq_length[kseq-1] += 1
                runlength = 0


    S2_seq_length = np.zeros(SeqN)
    for kseq in range(1,SeqN+1):
        
        runlength = 0
        for k in range(N):
            if S[k] == 2:
                runlength += 1
            else:
                
                if runlength != 0 and runlength == kseq:
                    S2_seq_length[kseq-1] += 1
                runlength = 0
    """

    S_seq_length = SeqLength(S,3)
    fig,ax = plt.subplots()
    #plt.plot(S0_seq_length)
    #plt.plot(S1_seq_length)
    #plt.plot(S2_seq_length)
    plt.plot(S_seq_length[0,:300])
    plt.plot(S_seq_length[1,:300])
    plt.plot(S_seq_length[2,:300])
    plt.show()

    fig,ax = plt.subplots()

    plt.title("log dwell times $\Delta$t between state changes")
    plt.plot(np.log(S_seq_length[0,:300]),label="C$_1$")
    plt.plot(np.log(S_seq_length[1,:300]),label="C$_2$")
    plt.plot(np.log(S_seq_length[2,:300]),label="O")
    plt.xlabel("$\Delta$t")
    plt.legend()
    plt.savefig("3statedwelltimes.png")
    plt.show()


    print("===== S0 seq ======")
    #print(S0_seq_length)
    print(S_seq_length[0,:300])
    print("===== S1 seq ======")
    #print(S1_seq_length)
    print(S_seq_length[1,:300])
    print("===== S2 seq ======")
    #print(S2_seq_length)
    print(S_seq_length[2,:300])





    print("===== histograms =====")
    fig,ax = plt.subplots()
    #plt.hist(S0_seq_length,bins=30)
    plt.hist(S_seq_length[0,:],bins=30)
    plt.title("S0")
    plt.show()

    fig,ax = plt.subplots()
    #plt.hist(S1_seq_length,bins=30)
    plt.hist(S_seq_length[1,:],bins=30)
    plt.title("S1")
    plt.show()

    fig,ax = plt.subplots()
    #plt.hist(S2_seq_length,bins=30)
    plt.hist(S_seq_length[2,:],bins=30)
    plt.title("S2")
    plt.show()




    print("===== collapse states to open/closed ======")
    #S[S==2] = 1
    #Sc collapsed
    Sc = S.copy()
    Sc[Sc==1] = 0 #We call state 1 for 0, so now we have 2 states being called 0
    Sc[Sc==2] = 1 #We rename state 2 to state 1, so we only have state 0,1 for SeqLength() function, so it isn't called 0,2 states
    print(Sc[0:200])

    fig,ax = plt.subplots()
    plt.title("Same simulation - states collapsed to just two: C,O")
    plt.plot(Sc[:500])

    plt.xlabel("t")
    plt.ylabel("state")
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_ylim([0,3])
    plt.savefig("3statesimulationCollapsed.png")
    plt.show()



        
    Sc_seq_length = SeqLength(Sc,2)
    """S1_seq_length = np.zeros(SeqN)
    for kseq in range(1,SeqN+1):
        
        runlength = 0
        for k in range(N):
            if S[k] == 1:
                runlength += 1
            else:
                
                if runlength != 0 and runlength == kseq:
                    S1_seq_length[kseq-1] += 1
                runlength = 0
    """
    fig,ax = plt.subplots()
    plt.hist(Sc_seq_length[1,:],bins=30)
    plt.title("collapsed open/closed, state 1")
    plt.show()

    fig,ax = plt.subplots()
    plt.plot(Sc_seq_length[1,:])
    plt.title("collapsed open/closed, state 1")
    plt.show()



    fig,ax = plt.subplots()
    plt.plot(np.log(Sc_seq_length[1,:]))
    plt.title("collapsed open/closed, state 1")
    plt.show()



    fig,ax = plt.subplots()
    plt.plot(Sc_seq_length[0,:])
    plt.title("collapsed open/closed, state 0")
    plt.show()



    #Skal måske lave en anden Seq legth counter? hvor den append run i stedet for +1 run..
    #For log histogram måske??

    #Også måske, lave den recount EFTER vi collapse C1 og C2...


    msk = Sc_seq_length[0,:] > 0
    logy = np.log(Sc_seq_length[0,:][msk])
    xspace = np.array([i+1 for i in range(len(Sc_seq_length[0,:]))])
    xspacemsk = xspace[msk]
    X = np.zeros((len(logy),2))
    X[:,0] = 1
    X[:,1] = xspacemsk
    XTX = np.dot(X.T,X)
    XTXinv = np.linalg.inv(XTX)
    beta = np.dot(XTXinv,np.dot(X.T,logy))
    print(beta)

    fig,ax = plt.subplots()
    #plt.plot(np.log(S_seq_length[0,:]))
    plt.scatter(xspacemsk,logy,label="C")
    plt.plot(xspacemsk,beta[0] + beta[1]*X[:,1],color="orange",linewidth=2,label="exp fit")
    plt.xlabel("$\Delta$t")
    plt.legend()
    plt.title("collapsed closed states {C$_1$,C$_2$} -> C")
    plt.savefig("collapse_fitexp.png")
    plt.show()




    print("============= eigenvalues, eigenvectors, and average state times ? =================")
    eigenvalues, eigenvectors = np.linalg.eig(P3)
    print(eigenvalues)
    print(eigenvectors)


    count0 = np.sum(S == 0)
    count1 = np.sum(S == 1)
    count2 = np.sum(S == 2)

    print(S == 2)
    print(count0/N,count1/N,count2/N)


    count0 = 0
    count1 = 0
    count2 = 0
    for k in range(N):
        if S[k] == 0:
            count0 += 1
        elif S[k] == 1:
            count1 += 1
        else:
            count2 += 1
    print("COUNT TIMES")
    print(count0/N,count1/N,count2/N)


    countvec = np.array([count0/N,count1/N,count2/N])

    print("===== test P^n regularity =======")
    P3_2 = np.dot(P3,P3)
    P3_3 = np.dot(P3_2,P3)
    P3_4 = np.dot(P3_3,P3)

    print(P3)
    print(P3_2)
    print(P3_3)
    print(P3_4)


    print("===== test long term distribution =====")

    x0 = np.array([0.3333,0.3333,0.3333])
    x0 = x0.T
    P3n = P3_4.copy()
    for k in range(1000):
        P3n = np.dot(P3n,P3)

    print(P3n)
    print(np.dot(P3n, x0))
    x1 = np.array([0.49995,0.09999,0.39996])
    print(np.dot(P3n, x1))
    print(np.dot(x1,P3n))
    x1 = x1.T
    print(np.dot(P3n, x1))


    print(np.dot(x0,P3n))
    print(np.dot(x1,P3n))


    print("eigenvectors")
    print(np.dot(P3n, eigenvectors[:,0]))
    print(np.dot(P3n, eigenvectors[:,1]))
    print(np.dot(P3n, eigenvectors[:,2]))
    print(np.dot(P3, eigenvectors[:,2]))



    print("==== Up to a constant ====")
    print(0.49995/0.09999)
    print(0.77151675/0.15430335)

    print(0.09999/0.402111)
    print(0.15430335/0.6172134)


    print("dominant right eigenvector vs steady state simulation")
    print(0.15430335/0.09999)
    print(0.77151675/0.49995)
    print(0.6172134/0.402111)


    print(eigenvectors[:,2])
    print(eigenvectors[:,2]/np.linalg.norm(eigenvectors[:,2]))


    print(countvec)
    print(countvec/np.linalg.norm(countvec))