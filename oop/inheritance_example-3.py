class Basemodel():
    def __init__(self,model_name):
        self.model_name=model_name
        self.is_loaded=False
    def load(self):
        print(f"loading {self.model_name} ..")
        self.is_loaded=True
class Textmodel(Basemodel):
    def __init__(self, model_name,max_length=1000):
        super().__init__(model_name)
        self.max_length=max_length

    def process_text(self,text):        
        if not self.is_loaded:
            self.load()
        if len(text)>self.max_length:
            text = text[:self.max_length]
        return f"Processed: {text}"


model=Textmodel("gpt-3.5-turbo",max_length=100)

result=model.process_text(text="Hello world")
print(result)   
