import tkinter as tk
import token
#regarde si cest un nombre
def is_number(token: str):
    try:
        float(token)
        return True
    except Exception:
        return False




def evaluate_postfix(postfix, fenetre):
    stack = []
    for token in postfix:
        #si cest un nombre
        if is_number(token):
            
            num = float(token)
            stack.append(num)
        elif token.isidentifier(): 
            tk.Label(fenetre, text=f"Impossible d'évaluer la variable: {token}").pack()
            return
        else:  
            if len(stack) < 2:
                tk.Label(fenetre, text="Erreur : expression postfix invalide:").pack()
                return
            #operateurs
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                res = a + b
            elif token == '-':
                res = a - b
            elif token == '*':
                res = a * b
            elif token == '/':
                try:
                    res = a / b
                except ZeroDivisionError:
                    tk.Label(fenetre, text="Erreur : division par zéro").pack()
                    return
            else:
                tk.Label(fenetre, text=f"Erreur : parenthèse non fermée").pack()
                return
            stack.append(res)
    #si il reste juste un chiffre
    if len(stack) == 1:
        result = stack[0]
        
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        tk.Label(fenetre, text="Resultat : " + str(result)).pack()
    else:
        tk.Label(fenetre, text=f"Erreur : expression postfix invalide").pack()

def infix_to_postfix(tokens, fenetre):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    output = []
    stack = []

    for token in tokens:
        if is_number(token) or token.isidentifier():  
            output.append(token)
        #si opperateur on regarde le stack pour voir sil y en a un de plus prioritaire ou egale et on le pop avant de mettre le nouveau
        elif token in precedence:  
            while (stack and stack[-1] in precedence and
                   precedence[stack[-1]] >= precedence[token]):
                output.append(stack.pop())
            stack.append(token)
        elif token == '(':  
            stack.append(token)
        elif token == ')':  
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if stack:
                stack.pop()  

    while stack: 
        output.append(stack.pop())

    
    tk.Label(fenetre, text="Postfix : ['" + "', '".join(output) + "']").pack()
    evaluate_postfix(output, fenetre)

    return output


def tokenize(zone_texte, fenetre):
    s = zone_texte.get()

    tokens = []
    i = 0
    prev_token = None 
    n = len(s)
    while i < n:
        c = s[i]
        #si le caractere est un espace, on l'ignore et on passe au suivant
        if c.isspace():
            i += 1
            continue
        #si cest un - on regarde le caractere davant pour savoir si cest un negatif ou une soustraction
        if c == '-':
            prev_char = None
            if prev_token is not None:
                prev_char = prev_token[-1]

            #si cest un chiffre negatif
            if prev_char is None or prev_char in '(+ -*/':
            
                j = i + 1
                num = '-'
                dot_count = 0
                if j < n and (s[j].isdigit() or s[j] == '.'):
                    while j < n and (s[j].isdigit() or s[j] == '.'):
                        if s[j] == '.':
                            dot_count += 1
                            if dot_count > 1:
                                break
                        num += s[j]
                        j += 1
                    tokens.append(num)
                    prev_token = num
                    i = j
                    continue
        #si cest une soustraction
        if c.isdigit() or c == '.':
            j = i
            num = ''
            dot_count = 0
            while j < n and (s[j].isdigit() or s[j] == '.'):
                if s[j] == '.':
                    dot_count += 1
                    if dot_count > 1:
                        break
                num += s[j]
                j += 1
            tokens.append(num)
            prev_token = num
            i = j
            continue
        #si cest un operateur ou une parenthese on lajoute au tokens
        if c in '+-*/()':
            tokens.append(c)
            prev_token = c
            i += 1
            continue
        #si signe inconnu
        if c not in ' +-*/()' and not c.isalnum() and c != '.':
            tk.Label(fenetre, text=f"Opérateur inconnu : {c}").pack()
            return

        tokens.append(c)
        prev_token = c
        i += 1
        
    infix_to_postfix(tokens, fenetre)

    
    
    
    
 
                
        

