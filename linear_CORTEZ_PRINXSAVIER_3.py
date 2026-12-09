import sys
import time

# typing animation if you want it cinematic or not
def typer(phrase, timer, end=True):   
    # for each letter in a word, there will be a delay before it prints the next letter
    for letter in phrase:
        print(letter, end='', flush=True)
        time.sleep(timer)
    
    if end:
        print("")

typer("fyi, if you wanna put floats (such as 1/3 or 0.3), pls input them as decimal. \nfor non terminating decimals, recommended to put in at most 10 decimal digits (e.g. 0.3333333333 for 1/3)", 0.01)
typer("\ninput the equations below !! ||||", 0.02)


ID_var1 = 0
ID_equal = 1
ID_var2 = 2
ID_val = 3

class equation:
    def __init__(self, text):
        self.coefficient = 1
        self.equal = 0
        self.coefficient_no_1 = 0
        self.coefficient_no_2 = 0

        self.coefficient_1 = []
        self.coefficient_2 = []
        self.id_index = [] ## stores variable affinity
        self.numbers = []


        self.var_1 = 0
        self.var_2 = 0

        self.equation = text.split()

    def coefficient_extractor(self):
        for terms in range(len(self.equation)):
            if "=" in self.equation[terms]:
                self.id_index.append(ID_equal)

        

            try:
                float(self.equation[terms].lstrip("+-"))

                self.numbers.append([terms, float(self.equation[terms])])
                self.id_index.append(ID_val)

                continue

            except ValueError:
                pass
                
   
            
            
            for specific in range(len(self.equation[terms])):
                if self.equation[terms][specific].isalpha():
                    self.var = [terms, specific] 
                    if self.var_1 == 0:
                        self.var_1 = self.equation[terms][specific]

                    elif self.var_2 == 0 and self.var_1 != self.equation[terms][specific]:
                        self.var_2 = self.equation[terms][specific]

                    if self.var_1 == self.equation[terms][specific]:
                        self.id_index.append(ID_var1)
                        self.coefficient_1.append([terms, 1, self.var_1])
                    

                    elif self.var_2 == self.equation[terms][specific]:
                        self.id_index.append(ID_var2)
                        self.coefficient_2.append([terms, 1, self.var_2])

                
            if self.var[1] == 1:
                if self.var_1 == self.equation[terms][specific]:
                    self.coefficient_1[self.coefficient_no_1][1] *= float(str(self.equation[terms][0]) + '1')
                    self.coefficient_no_1 += 1

                elif self.var_2 == self.equation[terms][specific]:
                    self.coefficient_2[self.coefficient_no_2][1] *= float(str(self.equation[terms][0]) + '1')
                    self.coefficient_no_2 += 1

            elif self.var[1] > 1:
                if self.var_1 == self.equation[terms][specific]:
                    self.coefficient_1[self.coefficient_no_1][1] = float(''.join(self.equation[terms][:self.var[1]]))
                    self.coefficient_no_1 += 1
                        
                elif self.var_2 == self.equation[terms][specific]:
                    self.coefficient_2[self.coefficient_no_2][1] = float(''.join(self.equation[terms][:self.var[1]]))
                    self.coefficient_no_2 += 1
        
    def six_hours_of_my_life_spent_here_btw(self):
        for i in range(len(self.id_index)):
            swapped = False
            for j in range(len(self.id_index)-1-i):
                if self.id_index[j+1] < self.id_index[j]:
                    if self.id_index[j] == ID_equal:
                        if self.id_index[j+1] == ID_var1:
                            for coef in range(len(self.coefficient_1)):
                                if j+1 == self.coefficient_1[coef][0]:
                                    self.coefficient_1[coef][1] *= -1 # transpose
                                
                    

                    if self.id_index[j+1] == ID_equal:
                        if self.id_index[j] == ID_val:
                            for num in range(len(self.numbers)):
                                if j == self.numbers[num][0]:
                                    self.numbers[num][1] *= -1
                                    

                        if self.id_index[j] == ID_var2:
                            for coef in range(len(self.coefficient_2)):
                                if j == self.coefficient_2[coef][0]:
                                    self.coefficient_2[coef][1] *= -1 # transpose



                    if self.id_index[j] == ID_var2: # VARIABLE CROSSOVER                       
                        for coef in range(len(self.coefficient_2)):
                            if j == self.coefficient_2[coef][0]:
                                
                                self.coefficient_2[coef][0] = j + 1
                    
                    if self.id_index[j+1] == ID_var2: # VARIABLE CROSSOVER                       
                        for coef in range(len(self.coefficient_2)):
                            if j+1 == self.coefficient_2[coef][0]:
                              
                                self.coefficient_2[coef][0] = j
            

        
                    if self.id_index[j] == ID_val: # VARIABLE CROSSOVER
                        for num in range(len(self.numbers)):
                            if j == self.numbers[num][0]:
                                self.numbers[num][0] = j + 1

                    if self.id_index[j+1] == ID_val: # VARIABLE CROSSOVER
                        for num in range(len(self.numbers)):
                            if j+1 == self.numbers[num][0]:
                                self.numbers[num][0] = j


                    if self.id_index[j+1] == ID_var1: # VARIABLE CROSSOVER
                        for coef in range(len(self.coefficient_1)):
                            if j+1 == self.coefficient_1[coef][0]:
                                self.coefficient_1[coef][0] = j
                    
                    if self.id_index[j] == ID_var1: # VARIABLE CROSSOVER
                        for coef in range(len(self.coefficient_1)):
                            if j == self.coefficient_1[coef][0]:
                                self.coefficient_1[coef][0] = j + 1
            

                    self.id_index[j], self.id_index[j+1] = self.id_index[j+1], self.id_index[j]
                    self.equation[j], self.equation[j+1] = self.equation[j+1], self.equation[j]
                    swapped = True


            if not swapped:
                break   

    def summarize(self):
        self.sum = 0
        self.coef_1_sum = 0
        self.coef_2_sum = 0

        for coef in self.coefficient_1:
            self.coef_1_sum += coef[1]
        
        for coef in self.coefficient_2:
            self.coef_2_sum += coef[1]

        for terms in self.numbers:
            self.sum += terms[1]

    def package(self):
        return [[self.coef_1_sum, self.var_1], [self.coef_2_sum, self.var_2], self.sum, self.id_index]


def the_actual_thing(equation1, equation2):
    var_1 = 0
    var_2 = 0
    MissingVar = False
    solved = False
    x = 0

    for i in range(len(equation1[:2])):
        for y in range(len(equation2[:2])):
            if equation1[i][0] == 0:
                if i == 0:
                    equation1[0][0], equation1[0][1], equation1[1][0], equation1[1][1] = equation1[1][0], equation1[1][1], equation1[0][0], equation1[0][1]
                    equation1[0][0] *= -1
                elif i == 1:
                    equation1[i] = [0, 0]

            if equation2[y][0] == 0:
                if y == 0:
                    equation2[0][0], equation2[0][1], equation2[1][0], equation2[1][1] = equation2[1][0], equation2[1][1], equation2[0][0], equation2[0][1]
                    equation2[0][0] *= -1
                elif y == 1:
                    equation2[y] = [0, 0]

    if equation1[0][0] == equation1[1][0] == equation2[0][0] == equation2[1][0] == equation1[2] == equation2[2] == 0:
        print("Infinite solutions")
        return

    if equation1[0][0] == equation1[1][0] == 0 and equation1[2] != 0:
        print("No solution")
        return

    elif equation2[0][0] == equation2[1][0] == 0 and equation2[2] != 0:
        print("No solution")
        return

    if equation1[0][0] == equation1[1][0] == equation1[2] == 0:
        if equation2[0][0] != 0 and equation2[0][0] != 0:
            if equation2[2] != 0:
                print("Infinite solutions") 
            else:
                print("No solution")
            return

    elif equation2[0][0] == equation2[1][0] == equation2[2] == 0:
        if equation1[0][0] != 0 and equation1[0][0] != 0:
            if equation1[2] != 0:
                print("Infinite solutions") 
            else:
                print("No solution")
            return

    if ((equation1[0][0] == equation1[1][0] == 0)) and equation1[0][1] != equation2[0][1] :
        if equation1[2] != 0:
            if equation2[2] != 0:
                if equation2[0][0] > equation2[1][0] == 0:
                    print(f"{equation2[0][1]} = {equation2[2]/equation2[0][0]}")
                else:
                    print("No solutions")

        elif equation1[2] == 0:
            if equation2[2] != 0:
                if equation2[0][0] > equation2[1][0] == 0:
                    print(f"{equation2[0][1]} = {equation2[2]/equation2[0][0]}")
                else:
                    print("No solutions")
                

        elif equation1[2] != 0:
            if equation2[2] == 0:
                if equation2[0][0] > equation2[1][0] == 0:
                    print(f"{equation2[0][1]} = {equation2[2]/equation2[0][0]}")
                else:
                    print("No solutions")

        elif equation1[2] == 0:
            if equation2[2] == 0:
                print("Infinite solutions")
        return

    if equation2[0][0] == equation2[1][0] == 0 and equation1[0][1] != equation2[0][1]:
        if equation2[2] != 0:
            if equation1[2] != 0:
                if equation1[0][0] > equation1[1][0] == 0:
                    print(f"{equation1[0][1]} = {equation1[2]/equation1[0][0]}")
                else:
                    print("No solutions")

        elif equation2[2] == 0:
            if equation1[2] != 0:
                if equation1[0][0] > equation1[1][0] == 0:
                    print(f"{equation1[0][1]} = {equation1[2]/equation1[0][0]}")
                else:
                    print("No solutions")
                

        elif equation2[2] != 0:
            if equation1[2] == 0:
                if equation1[0][0] > equation1[1][0] == 0:
                    print(f"{equation1[0][1]} = {equation1[2]/equation1[0][0]}")
                else:
                    print("No solutions")

        elif equation2[2] == 0:
            if equation1[2] == 0:
                print("Infinite solutions")
        return

    if equation1[1][1] == 0 and equation2[1][1] == 0 and equation1[0][1] != equation2[0][1]:
        print(f"{equation1[0][1]} = {equation1[2]/equation1[0][0]}") 
        print(f"{equation2[0][1]} = {equation2[2]/equation2[0][0]}") 
        return


    if equation1[0][1] == equation2[0][1]:
        if equation1[1][0] == equation2[1][0] == 0:
            if equation1[2]/equation1[0][0] == equation2[2]/equation2[0][0]:
                print(f"{equation1[0][1]} = {equation1[2]/equation1[0][0]}")
                return
            else:
                print("No solution")
                return

    if equation1[0][1] != equation2[1][1] and equation1[1][1] != equation2[0][1]:
        if equation1[0][1] != equation2[0][1] and equation1[1][1] != equation2[1][1]:
            print('Mismatching varaibles')
            return

    if (equation1[0][1] == equation2[1][1] or equation1[1][1] == equation2[0][1]):
        if equation1[0][1] == equation2[1][1] or equation1[1][1] == equation2[0][1]:
            if equation2[1][1] == 0:
                pass

            elif equation1[1][1] == 0:
                pass
            
            else:
                equation2[0][0] *= -1
                equation2[1][0] *= -1

    elif equation1[0][1] == equation2[0][1]:
        if equation1[1][1] != equation2[1][1]:
            if equation2[1][1] == 0:        # eq2 has no y -> flip eq1 instead
                equation1[1][0] *= -1
                equation1[0][0] *= -1
            else:
                equation2[1][0] *= -1
                equation2[0][0] *= -1

    elif equation1[0][1] != equation2[0][1]:
        equation1[1][0] *= -1
        equation1[0][0] *= -1     


    for i in range(len(equation1[:2])):
        for y in range(len(equation2[:2])):
           
            if equation1[i][1] == equation2[y][1] and equation1[1][1] != 0 and equation2[1][1] != 0:
                var_1 = equation1[i][1]
                scale = equation1[i][0]/equation2[y][0]
                break

            if equation1[1][1] == 0 or equation2[1][1] == 0:
                MissingVar = True

                if equation1[1][1] == 0:
                    x = equation1[2]/equation1[0][0]
                    var_1 = equation1[0][1]

                elif equation2[1][1] == 0:
                    x = equation2[2]/equation2[0][0]
                    var_1 = equation2[0][1]

        if var_1 != 0:
            break

    for i in range(len(equation1[:2])):
        for y in range(len(equation2[:2])):
            if equation1[i][1] == equation2[y][1]:

                if equation2[1][0] == 0 and equation1[1][0] == 0:
                    var_2 = equation2[0][1]

                elif equation1[1][0] == 0:
                    if equation2[1][1] != var_1:
                        var_2 = equation2[1][1]
                    
                    elif equation2[0][1] != var_1:
                        var_2 = equation2[0][1]

                    else:
                        print("Error: no second var")        

                elif equation2[1][0] == 0:
                    if equation1[1][1] != var_1:
                        var_2 = equation1[1][1]
                    
                    elif equation1[0][1] != var_1:
                        var_2 = equation1[0][1]
                    
                    else:
                        print("Error: no second var")



                else:
                    if equation1[1][1] != var_1:
                        var_2 = equation1[1][1]

                if not MissingVar:
                    for iii in range(len(equation1[:2])):
                        for yyy in range(len(equation2[:2])):
                            if equation1[iii][1] == equation2[yyy][1] != var_1:
                                x = equation1[iii][0] - scale * equation2[yyy][0]

                    break

        if var_2 != 0:
            break
                
    if equation1[1][1] != 0 and equation2[1][1] != 0:
        constant = scale * equation2[2] - equation1[2]



    if equation1[1][1] == 0 or equation2[1][1] == 0:
        print(f"{var_1} = {round(x, 2)}")
        
    else:
        if abs(x) < 1e-9 and abs(constant) < 1e-9:
            pass

        else:
            if constant != 0 and x == 0:
                print(f"No solution")
                return
            
            elif constant == x == 0:
                print(f"Infinite solutions")
            
            else:
                print(f"{var_2} = {round(constant/x, 2)}")
        

    if equation1[1][1] == 0:
        for i in range(len(equation2[:2])):
            for m in range(len(equation2[:2])):
                if equation2[i][1] == var_1 and equation2[m][1] == var_2:
                    y = (equation2[i][0]*x + equation2[2])/equation2[m][0]

                    solved = True
                    break
                    
                elif equation2[0][1] == var_2:
                    y = (equation2[2]/equation2[0][0])
                    
            if solved:
                break
            
        print(f"{var_2} = {round(y, 2)}")
        return

    elif equation2[1][1] == 0:
        for i in range(len(equation1[:2])):
            for m in range(len(equation1[:2])):
                if equation1[i][1] == var_1 and equation1[m][1] == var_2:
                    y = (equation1[i][0]*x + equation1[2])/equation1[m][0]

                    solved = True
                    break

                elif equation1[0][1] == var_2:
                    y = (equation1[2]/equation1[0][0])
            
            if solved:
                break
                    
        print(f"{var_2} = {round(y, 2)}")
        return
        
    else:   
        if abs(x) < 1e-9:
            if abs(constant) < 1e-9:
                print("Infinite Solutions!!")
            else:
                print("No Solution!!")
        

        else:
            print(f"{var_1} = {round((equation1[1][0] * (constant/x) + equation1[2])/(equation1[0][0]), 2)}")

        return
    

equation_1 = equation(input('Input first equation: '))
equation_2 = equation(input('Input second equation: '))

equation_1.coefficient_extractor()
equation_2.coefficient_extractor()


equation_1.six_hours_of_my_life_spent_here_btw()
equation_2.six_hours_of_my_life_spent_here_btw()


equation_1.summarize()
equation_2.summarize()

print("\nResult: ", end='')

the_actual_thing(equation_1.package(), equation_2.package())






