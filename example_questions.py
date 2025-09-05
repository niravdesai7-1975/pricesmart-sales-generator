#!/usr/bin/env python3
"""
Example questions you can ask the SageMaker Endpoint as Tool application.
"""

def show_example_questions():
    """Show example questions you can ask."""
    print("🤖 SageMaker Endpoint as Tool - Example Questions")
    print("=" * 60)
    
    print("\n📋 **GENERAL QUESTIONS:**")
    general_questions = [
        "Hello, what can you help me with?",
        "What SageMaker endpoints do you have available?",
        "How do I use the SageMaker tools?",
        "What can you analyze for me?",
        "Help me understand what you can do"
    ]
    for i, q in enumerate(general_questions, 1):
        print(f"{i}. {q}")
    
    print("\n📊 **DATA ANALYSIS QUESTIONS:**")
    data_questions = [
        "Analyze this text: 'I love this product!'",
        "Classify this data: [1.0, 2.0, 3.0, 4.0]",
        "What's the sentiment of this review: 'This is terrible, I hate it!'",
        "Process this information using my model",
        "Help me understand this dataset"
    ]
    for i, q in enumerate(data_questions, 1):
        print(f"{i}. {q}")
    
    print("\n🔬 **MACHINE LEARNING QUESTIONS:**")
    ml_questions = [
        "Use the SageMaker endpoint to predict the outcome",
        "Run inference on this dataset",
        "What does my model think about this input?",
        "Make a prediction using my deployed model",
        "Help me interpret these model results"
    ]
    for i, q in enumerate(ml_questions, 1):
        print(f"{i}. {q}")
    
    print("\n📝 **TEXT PROCESSING QUESTIONS:**")
    text_questions = [
        "Summarize this text: 'Long article content here...'",
        "Extract key information from this document",
        "Translate this text to Spanish",
        "Generate a response to this message",
        "Help me write a professional email"
    ]
    for i, q in enumerate(text_questions, 1):
        print(f"{i}. {q}")
    
    print("\n🖼️ **IMAGE ANALYSIS QUESTIONS:**")
    image_questions = [
        "Analyze this image using my computer vision model",
        "What objects do you see in this picture?",
        "Classify this image as safe or unsafe",
        "Help me understand what's in this image"
    ]
    for i, q in enumerate(image_questions, 1):
        print(f"{i}. {q}")
    
    print("\n📈 **BUSINESS INTELLIGENCE QUESTIONS:**")
    business_questions = [
        "What insights can you provide about this data?",
        "Help me understand these metrics",
        "What trends do you see in this information?",
        "Help me make a business decision based on this data"
    ]
    for i, q in enumerate(business_questions, 1):
        print(f"{i}. {q}")
    
    print("\n🛠️ **TECHNICAL QUESTIONS:**")
    tech_questions = [
        "How do I add a new SageMaker endpoint?",
        "What's the status of my models?",
        "Help me troubleshoot this error",
        "How can I improve my model performance?"
    ]
    for i, q in enumerate(tech_questions, 1):
        print(f"{i}. {q}")
    
    print("\n" + "=" * 60)
    print("💡 **HOW TO USE:**")
    print("1. Run: python3 main.py")
    print("2. When you see 'You:', type any of these questions")
    print("3. Press Enter to send your question")
    print("4. Type 'quit' to exit")
    print("\n🎯 **TIP:** Be specific about what you want to analyze or process!")
    print("   The more details you provide, the better the response!")

if __name__ == "__main__":
    show_example_questions()
