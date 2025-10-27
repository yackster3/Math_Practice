import math
import random

#Finds the solution to a problem of the form
#num*base + num*base**2+...+num*base**count
def SumOfPowerAns(base, num, count):
    return int((base**(count+1)-base)*num/(base-1)+num)

#This function checks the SumOfPowerAns function and
#returns a string with the question. If the SumOfPowerAns
#function is built incorrectly, it raises a ValueError.
def SumOfPowerQuestion(base_r, num_r, count_r):

    #Checks the conditions to ensure the problem will be valid
    base = random.randint(round(min(base_r)),round(max(base_r)))
    num = random.randint(round(max(min(num_r),1)),
    round(min(max(num_r),base-1)))
    count = random.randint(round(min(count_r)),round(max(count_r)))

    #initialize the string for results
    q = "Find the value of the sum: "
    test = 0
    #The loop both calculates the sum, and generates the string
    for i in range(0, count+1):
        if i == 0:
            q += f"{num}+"
        elif i == 1:
            q += f"{num}x{base}+"
        elif i < count:
            q += f"({num}x{base}^{i})+"
        else:
            q += f"({num}x{base}^{i})"
        test+=num*base**i

    answer = SumOfPowerAns(base,num,count)

    #Checks the answer is correct
    if test == answer:
        return q, answer #Success
    else:
        #ValueError when the answer and result don't match.
        raise ValueError(f"Answer mismatch check \
        test:{test}, answer{answer} for question {q}")

def pythagorean_triples(n):
    trip = []
    for i in range(1,n):
        for j in range(i+1, n):
            for k in range(j+1,n):
                if i**2+j**2==k**2:
                    trip.append((i,j,k))
    return trip

def pythagorean_triple_density(accept = .1**100):
    error = accept+1
    ans = 1
    n = 5
    while accept < error:
        n+=100
        circ_count = len(pythagorean_triples(n))
        sqr_count = n**2/2
        error = ans-circ_count/sqr_count
        ans = circ_count/sqr_count
        print(f"error: {error} and ans: {ans}, n: {n}")

    return ans, circ_count, sqr_count , n
