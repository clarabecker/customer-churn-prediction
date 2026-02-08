from data.data_request import Genero, MultipleLines, InternetServices, ContractType, PaymentMethods

def tratar_genero(gen : Genero):
    if gen == Genero.MASCULINO:
        return True
    elif gen == Genero.FEMININO:
        return False 
    
def tratar_multiplelines(mult : MultipleLines):
    if mult == MultipleLines.SIM:
        return True 
    elif mult == MultipleLines.NAO:
        return False 
    
def multiplelines_ex(mul : MultipleLines):
    if mul == MultipleLines.SEM_TELEFONE:
        return True
    else:
        return False 
    
def tratar_internetservices(inter : InternetServices):
    if inter == InternetServices.SIM:
        return True
    elif inter == InternetServices.NAO:
        return False 
    
def internetservices_ex(inter : InternetServices):
    if inter == InternetServices.SEM_INTERNET:
        return True 
    else: 
        return False 

def contrato_mensal(cont : ContractType):
    if cont == ContractType.MENSAL:
        return True
    else: 
        return False 

def contrato_umano(cont : ContractType):
    if cont == ContractType.UMANO:
        return True
    else: 
        return False 

def contrato_doisanos(cont : ContractType):
    if cont == ContractType.DOISANOS:
        return True
    else: 
        return False 
    
def pagamento_credito(pay : PaymentMethods):
    if pay == PaymentMethods.CREDIT:
        return True 
    else:
        return False 
    
def pagamento_eletronico(pay : PaymentMethods):
    if pay == PaymentMethods.ELETRONIC:
        return True
    else: 
        return False 
    
def pagamento_email(pay : PaymentMethods):
    if pay == PaymentMethods.MAILED:
        return True 
    else:
        return False 