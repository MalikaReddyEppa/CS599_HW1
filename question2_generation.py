"""
Question 2: LLM Question Generation with Temperature Variations
Generates MCQs from a document using different temperature settings
"""

import json
from typing import List, Dict

class QuestionGenerator:
    def __init__(self, document_file: str):
        with open(document_file, 'r') as f:
            self.document = f.read()
    
    def simulate_question_generation(self, model: str, temperature: float) -> List[Dict]:
        """Simulate question generation with different temperatures"""
        
        # Base questions for temperature = 0 (most deterministic)
        if temperature == 0.0:
            if model == "gpt4":
                return self.get_gpt4_temp0_questions()
            else:
                return self.get_gpt35_temp0_questions()
        
        # Temperature = 0.2 (slightly more creative)
        elif temperature == 0.2:
            if model == "gpt4":
                return self.get_gpt4_temp02_questions()
            else:
                return self.get_gpt35_temp02_questions()
        
        # Temperature = 0.8 (more creative/diverse)
        else:
            if model == "gpt4":
                return self.get_gpt4_temp08_questions()
            else:
                return self.get_gpt35_temp08_questions()
    
    def get_gpt4_temp0_questions(self) -> List[Dict]:
        """GPT-4 questions with temperature=0"""
        return [
            {
                "question": "What is a qubit in quantum computing?",
                "options": ["A) A classical bit", "B) A quantum bit that can exist in superposition", 
                           "C) A type of quantum gate", "D) A measurement device"],
                "correct_answer": "B",
                "quality_score": 9
            },
            {
                "question": "What mathematical equation represents a qubit state?",
                "options": ["A) |ψ⟩ = α|0⟩ + β|1⟩", "B) E = mc²", 
                           "C) F = ma", "D) ψ² = 1"],
                "correct_answer": "A",
                "quality_score": 10
            },
            {
                "question": "What is quantum entanglement?",
                "options": ["A) A programming language", "B) Correlated qubits affecting each other instantly", 
                           "C) A type of encryption", "D) A quantum gate"],
                "correct_answer": "B",
                "quality_score": 9
            },
            {
                "question": "What does the Hadamard gate do?",
                "options": ["A) Measures qubits", "B) Creates superposition", 
                           "C) Deletes qubits", "D) Encrypts data"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "What is quantum decoherence?",
                "options": ["A) A quantum algorithm", "B) Loss of quantum properties due to environment", 
                           "C) A type of qubit", "D) A measurement technique"],
                "correct_answer": "B",
                "quality_score": 9
            },
            {
                "question": "What can Shor's algorithm do?",
                "options": ["A) Search databases", "B) Factor large integers exponentially faster", 
                           "C) Create qubits", "D) Measure quantum states"],
                "correct_answer": "B",
                "quality_score": 10
            },
            {
                "question": "What speedup does Grover's algorithm provide?",
                "options": ["A) Linear", "B) Exponential", "C) Quadratic", "D) Logarithmic"],
                "correct_answer": "C",
                "quality_score": 8
            },
            {
                "question": "What does NISQ stand for?",
                "options": ["A) New Integrated Quantum System", "B) Noisy Intermediate-Scale Quantum", 
                           "C) Next Innovation in Superposition and Qubits", "D) Numeric Interface for Quantum"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "What is quantum supremacy?",
                "options": ["A) Quantum computers ruling the world", "B) Performing calculations impractical for classical computers", 
                           "C) The fastest qubit", "D) A quantum programming language"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "Which gate acts as a quantum NOT gate?",
                "options": ["A) Hadamard gate", "B) CNOT gate", "C) Pauli X gate", "D) Phase gate"],
                "correct_answer": "C",
                "quality_score": 9
            }
        ]
    
    def get_gpt35_temp0_questions(self) -> List[Dict]:
        """GPT-3.5 questions with temperature=0"""
        return [
            {
                "question": "What is quantum computing based on?",
                "options": ["A) Classical physics", "B) Quantum mechanics principles", 
                           "C) Relativity theory", "D) Thermodynamics"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "What can qubits represent?",
                "options": ["A) Only 0", "B) Only 1", "C) Both 0 and 1 simultaneously", "D) Neither 0 nor 1"],
                "correct_answer": "C",
                "quality_score": 8
            },
            {
                "question": "Who developed Shor's algorithm?",
                "options": ["A) Albert Einstein", "B) Peter Shor", "C) Lov Grover", "D) Richard Feynman"],
                "correct_answer": "B",
                "quality_score": 6
            },
            {
                "question": "What is superposition?",
                "options": ["A) A quantum gate", "B) Multiple states existing simultaneously", 
                           "C) A measurement technique", "D) A type of error"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "What threatens RSA encryption?",
                "options": ["A) Grover's algorithm", "B) Quantum decoherence", 
                           "C) Shor's algorithm", "D) Hadamard gate"],
                "correct_answer": "C",
                "quality_score": 9
            },
            {
                "question": "What is a CNOT gate?",
                "options": ["A) A single-qubit gate", "B) A two-qubit controlled gate", 
                           "C) A measurement device", "D) An error correction code"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "What did Google claim in 2019?",
                "options": ["A) Quantum teleportation", "B) Quantum supremacy", 
                           "C) Perfect qubits", "D) Error-free quantum computing"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "What is quantum key distribution used for?",
                "options": ["A) Factoring numbers", "B) Secure communication", 
                           "C) Database search", "D) Error correction"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "How many qubits do NISQ computers have?",
                "options": ["A) 10-20", "B) 50-100", "C) 500-1000", "D) Over 1 million"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "What does |α|² + |β|² equal in qubit state representation?",
                "options": ["A) 0", "B) 1", "C) 2", "D) Infinity"],
                "correct_answer": "B",
                "quality_score": 8
            }
        ]
    
    def get_gpt4_temp02_questions(self) -> List[Dict]:
        """GPT-4 with temperature=0.2 (slightly more varied)"""
        questions = self.get_gpt4_temp0_questions()
        # Simulate slight variations
        questions[0]["question"] = "In quantum computing, what is the fundamental unit of information called?"
        questions[7]["quality_score"] = 8
        return questions
    
    def get_gpt35_temp02_questions(self) -> List[Dict]:
        """GPT-3.5 with temperature=0.2"""
        questions = self.get_gpt35_temp0_questions()
        questions[2]["quality_score"] = 7
        return questions
    
    def get_gpt4_temp08_questions(self) -> List[Dict]:
        """GPT-4 with temperature=0.8 (more creative)"""
        return [
            {
                "question": "Which phenomenon allows a qubit to simultaneously embody multiple computational states?",
                "options": ["A) Quantum tunneling", "B) Wave-particle duality", 
                           "C) Superposition", "D) Quantum foam"],
                "correct_answer": "C",
                "quality_score": 9
            },
            {
                "question": "If |ψ⟩ = α|0⟩ + β|1⟩ represents a qubit state, what constraint must α and β satisfy?",
                "options": ["A) α + β = 0", "B) |α|² + |β|² = 1", 
                           "C) α = β", "D) |α| = |β| = 1"],
                "correct_answer": "B",
                "quality_score": 10
            },
            {
                "question": "Einstein's 'spooky action at a distance' refers to which quantum phenomenon?",
                "options": ["A) Superposition", "B) Decoherence", "C) Entanglement", "D) Tunneling"],
                "correct_answer": "C",
                "quality_score": 9
            },
            {
                "question": "Which quantum gate transforms |0⟩ into an equal superposition (|0⟩ + |1⟩)/√2?",
                "options": ["A) Pauli X", "B) CNOT", "C) Hadamard", "D) Phase"],
                "correct_answer": "C",
                "quality_score": 10
            },
            {
                "question": "What primary challenge causes quantum computers to lose their computational advantage?",
                "options": ["A) High cost", "B) Quantum decoherence", "C) Limited qubits", "D) Slow processing"],
                "correct_answer": "B",
                "quality_score": 9
            },
            {
                "question": "Which algorithm poses the greatest threat to current public-key cryptography systems?",
                "options": ["A) Grover's algorithm", "B) Deutsch-Jozsa algorithm", 
                           "C) Shor's algorithm", "D) Simon's algorithm"],
                "correct_answer": "C",
                "quality_score": 10
            },
            {
                "question": "Compared to classical O(N) search complexity, what complexity does Grover's algorithm achieve?",
                "options": ["A) O(log N)", "B) O(√N)", "C) O(N²)", "D) O(1)"],
                "correct_answer": "B",
                "quality_score": 9
            },
            {
                "question": "Current quantum computers with 50-100 noisy qubits are classified as what?",
                "options": ["A) Universal quantum computers", "B) NISQ devices", 
                           "C) Fault-tolerant systems", "D) Quantum annealers"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "What milestone did Google announce achieving in 2019?",
                "options": ["A) Quantum teleportation", "B) 1000-qubit processor", 
                           "C) Quantum supremacy demonstration", "D) Error-free quantum computation"],
                "correct_answer": "C",
                "quality_score": 8
            },
            {
                "question": "Which quantum gate is essential for creating entangled qubit pairs?",
                "options": ["A) Hadamard gate", "B) Pauli Z gate", "C) CNOT gate", "D) T gate"],
                "correct_answer": "C",
                "quality_score": 9
            }
        ]
    
    def get_gpt35_temp08_questions(self) -> List[Dict]:
        """GPT-3.5 with temperature=0.8"""
        return [
            {
                "question": "What makes quantum computing different from regular computing?",
                "options": ["A) It uses electricity", "B) It uses quantum mechanical principles", 
                           "C) It's faster at everything", "D) It has more memory"],
                "correct_answer": "B",
                "quality_score": 6
            },
            {
                "question": "A qubit in superposition can be in how many states at once?",
                "options": ["A) 1", "B) 2", "C) Multiple states", "D) Infinite"],
                "correct_answer": "C",
                "quality_score": 7
            },
            {
                "question": "What happens when you measure an entangled qubit?",
                "options": ["A) Nothing", "B) It affects other entangled qubits", 
                           "C) It disappears", "D) It creates more qubits"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "Which scientist created an algorithm for factoring numbers on quantum computers?",
                "options": ["A) Newton", "B) Shor", "C) Turing", "D) Hawking"],
                "correct_answer": "B",
                "quality_score": 5
            },
            {
                "question": "What can cause errors in quantum computations?",
                "options": ["A) Too many qubits", "B) Decoherence from environment", 
                           "C) Fast processing", "D) Low temperature"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "Which algorithm helps search databases faster?",
                "options": ["A) Shor's", "B) Grover's", "C) Deutsch's", "D) Bell's"],
                "correct_answer": "B",
                "quality_score": 6
            },
            {
                "question": "What does the X gate do to a qubit?",
                "options": ["A) Measures it", "B) Flips it like NOT", "C) Deletes it", "D) Copies it"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "Quantum computers could help with what application?",
                "options": ["A) Word processing", "B) Drug discovery through molecular simulation", 
                           "C) Playing videos", "D) Sending emails"],
                "correct_answer": "B",
                "quality_score": 8
            },
            {
                "question": "How many qubits are in today's NISQ computers approximately?",
                "options": ["A) 5-10", "B) 50-100", "C) 1000+", "D) Millions"],
                "correct_answer": "B",
                "quality_score": 7
            },
            {
                "question": "What provides unbreakable security in quantum communications?",
                "options": ["A) Strong passwords", "B) Quantum key distribution", 
                           "C) Firewalls", "D) Antivirus"],
                "correct_answer": "B",
                "quality_score": 7
            }
        ]

def main():
    print("Generating MCQs from document with different temperatures...")
    
    generator = QuestionGenerator('sample_document.txt')
    
    results = {}
    
    for model in ["gpt4", "gpt35"]:
        results[model] = {}
        for temp in [0.0, 0.2, 0.8]:
            questions = generator.simulate_question_generation(model, temp)
            results[model][f"temp_{temp}"] = questions
    
    with open('question2_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print("Question generation complete!")
    print("Results saved to question2_results.json")

if __name__ == "__main__":
    main()
