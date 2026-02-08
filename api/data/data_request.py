from pydantic import BaseModel
from enum import Enum

class Genero(Enum):
    MASCULINO = 'Masculino'
    FEMININO = 'Feminino'

class MultipleLines(Enum):
    SIM = 'sim'
    NAO = 'não'
    SEM_TELEFONE = 'sem serviço de telefone'

class InternetServices(Enum):
    SIM = 'sim'
    NAO = 'não'
    SEM_INTERNET = 'sem serviço de internet'

class ContractType(Enum):
    MENSAL = 'mensal'
    UMANO = '1 ano'
    DOISANOS = '2 anos'

class PaymentMethods(Enum):
    CREDIT = 'cartão de crédito'
    ELETRONIC = 'cheque eletrônico'
    MAILED = 'cheque por email'

class Request(BaseModel):
    SeniorCitizen : bool                   
    tenure : int                                
    MonthlyCharges : float                                                                        
    Partner_Yes: bool
    Dependents_Yes: bool 
    PhoneService_Yes: bool  
    gender: Genero                         
    PaperlessBilling_Y : bool     
    MultipleLine : MultipleLines                           
    InternetService : InternetServices                         
    OnlineSecurity : InternetServices    
    OnlineBackup : InternetServices                           
    DeviceProtection : InternetServices
    TechSupport : InternetServices
    StreamingTV : InternetServices
    StreamingMovies : InternetServices
    Contract_Type : ContractType 
    PaymentMethod : PaymentMethods

  
  
    