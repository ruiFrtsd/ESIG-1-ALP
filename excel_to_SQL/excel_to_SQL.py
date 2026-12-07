from pandas import *


def work():
    return True 
def data_check():
    #to be done
    return True

def data_read(type_of_input_document,origine_file_SRC):
    match type_of_input_document:
            case "CSV" | "csv" | "1" :
                     print("c'est du CSV")
            case "Excel" | "excel" | "EXCEL" | "xlsx"| "2":
                     print("c'est un excel")
            case "JSON" | "json" | "3":
                     print("c'est du json")
            case _ :
                     print("inconnu au bataillon ou pas encore pris en charge")
    

def user_input():
    type_of_input_document = input("Type of input data (1 => CSV, 2 => EXCEL, 3 => JSON) : ")
    origine_file_SRC = input("Type SRC dir of the file : ")
    output_file_dir = input("Where to output the file : ")
    type_of_SQL_output = input("What kinda of SQL output ? : ")
    
    return type_of_input_document,origine_file_SRC,output_file_dir,type_of_SQL_output
    
def main():
    type_of_input_document, origine_file_SRC, output_file_dir, type_of_SQL_output = user_input()
    print("*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")
    data_read(type_of_input_document,origine_file_SRC)
    
if __name__ == "__main__":
    main()