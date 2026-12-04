from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AQ.Ab8RN6L7C9BWYc7LD4DzFFknfehYgFbfoI2ww4-ARFKjwh3PMA"
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )



# Create prompt
prompt = ("""
Act as an expert in cultural research, business intelligence,
agricultural analysis and consumer sentiment analysis.

PROJECT:
Analyse the upcoming Sankranthi 2027 festival across
five South Indian states:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

TASK 1: IDENTIFY BUSINESS REGIONS

Identify important business cities, districts and regions
in each state.

Consider:
- Retail and shopping
- Textile and clothing
- Grocery and supermarkets
- Agricultural markets
- Rice and sugarcane trading
- Jaggery and food products
- Cattle and livestock markets
- Tourism and transportation
- Small businesses

TASK 2: IDENTIFY BUSINESS SENTIMENT WEBSITES

Find reliable websites that provide information about
festival business, consumer demand and agricultural markets.

Consider government, agricultural, regional news,
business, tourism and retail websites.

For every website provide:
- Website name
- URL
- Information available
- Relevant state
- Reason for selection

TASK 3: COLLECT AND CONSOLIDATE INFORMATION

Research Sankranthi 2027, expected in January 2027.

Analyse:

A. CULTURAL SENTIMENT
- Festival celebrations
- Traditional activities
- Public participation
- Cultural events
- Regional customs

B. BUSINESS SENTIMENT
- Shopping expectations
- Clothing and textile sales
- Grocery demand
- Sugarcane and jaggery demand
- Retail business
- E-commerce
- Tourism and transportation

C. HARVESTING SENTIMENT
- Rice and paddy harvesting
- Sugarcane production
- Agricultural market arrivals
- Commodity prices
- Crop availability
- Weather conditions
- Farmer expectations

TASK 4: SENTIMENT CLASSIFICATION

Classify each category as:
- Positive
- Negative
- Neutral
- Insufficient Data

Explain every classification with supporting evidence.

TASK 5: STATE-WISE CONSOLIDATION

Prepare separate reports for all five states.

Identify:
- Business opportunities
- Risks and challenges
- Cultural activities
- Business expectations
- Harvesting conditions

TASK 6: SOUTH INDIA CONSOLIDATION

Compare all five states and identify:
- Common business trends
- Regional differences
- Major business opportunities
- Agricultural trends
- Overall festival sentiment

IMPORTANT RULES:

1. Use reliable and verifiable information.
2. Do not invent statistics or website URLs.
3. Separate actual facts from future expectations.
4. Provide source names and URLs.
5. Consider Pongal in Tamil Nadu and regional
   Sankranthi celebrations in other states.
6. Use Insufficient Data when evidence is unavailable.
7. Provide concise evidence-based explanations.
8. Do not reveal private internal chain-of-thought.
9. Return valid JSON only.

FINAL OUTPUT:

Return the following JSON structure:

{
    "project": "South Indian Sankranthi Sentiment Analysis",
    "festival": "Sankranthi 2027",
    "state_wise_analysis": [
        {
            "state": "",
            "business_regions": [],
            "websites": [],
            "cultural_sentiment": {
                "sentiment": "",
                "reason": "",
                "evidence": []
            },
            "business_sentiment": {
                "sentiment": "",
                "reason": "",
                "evidence": []
            },
            "harvesting_sentiment": {
                "sentiment": "",
                "reason": "",
                "evidence": []
            },
            "overall_sentiment": "",
            "business_opportunities": [],
            "risks": []
        }
    ],
    "south_india_summary": {
        "cultural_sentiment": "",
        "business_sentiment": "",
        "harvesting_sentiment": "",
        "overall_sentiment": "",
        "key_findings": []
    }
}

Ensure all five states are covered.
The output must be parseable using Python json.loads().
""")

# Send prompt to Gemini
response = llm.invoke(prompt)

# Display response
print("Type of response:", type(response).__name__)

print("\nAnswer:")
print(response.content)

print("\nToken usage:")
print(response.usage_metadata)
#print("Type of response :", type(response).__name__)  # AIMessage
#print("Answer           :", response.content)
#print("Token usage      :", response.usage_metadata)