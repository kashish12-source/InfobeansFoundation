# 13. File Export System
# Problem Statement

# Application exports files in multiple formats.

# Create:

# abstract class Exporter

# Child:

# PDFExporter
# ExcelExporter
# CSVExporter
import pickle
import json
from abc import ABC,abstractmethod
class Exporter(ABC):
    @abstractmethod
    def exporter(self):
        pass 
    
    @abstractmethod
    def read_content(self):
        pass 

class PdfExporter(Exporter):
    def __init__(self,message):
        self.__message = message
    
    def exporter(self):
        with open("Pdfexporter.pkl" ,"wb")as f:
            pickle.dump(self.__message,f)
            print("PDF exported to successfully")
    
    def read_content(self):
        try:
            with open("Pdfexporter.pkl","rb")as f:
                while True:
                    data = pickle.load(f)
                    print(data)
        except EOFError as e:
            print("End of line")
        except OSError as e:
            print(e)

    def __str__(self):
        return f"{self.__message}"

class ExcelExporter(Exporter):
    def __init__(self,message):
        self.__message = message
        
    
    def exporter(self):
        with open("excelexporter.json" ,"wb")as f:
            pickle.dump(self.__message,f)
            print("Excel is exported successfully")
    
    def read_content(self):
        try:
            with open("excelexporter.pkl","rb")as f:
                while True:
                    data = pickle.load(f)
                    print(data)
        except EOFError as e:
            print("End of line")
        except OSError as e:
            print(e)

    def __str__(self):
        return f"{self.__message}"

class CSVExporter(Exporter):
    def __init__(self,message):
        self.__message = message

    
    def exporter(self):
        with open("Pdfexporter.pkl" ,"wb")as f:
            pickle.dump(self.__message,f)
            print("PDF exported to successfully")
    
    def read_content(self):
        try:
            with open("Pdfexporter.pkl","rb")as f:
                while True:
                    data = pickle.load(f)
                    print(data)
        except EOFError as e:
            print("End of line")
        except OSError as e:
            print(e)

    def __str__(self):
        return f"{self.__message}"
pdf = PdfExporter("hello how are you kashish ")
pdf.exporter()
pdf.read_content()


