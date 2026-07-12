"""
=============================================================
  IBM Travel Planner Agent — Watsonx.ai / Granite Client
=============================================================
Handles authentication, model initialization, and inference
calls to IBM Watsonx.ai using the IBM Granite model.
"""

import os
import logging
from typing import Generator
from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from modules.agent_instructions import build_system_prompt

logger = logging.getLogger(__name__)


class WatsonxTravelClient:
    """
    Manages the IBM Watsonx.ai connection and provides
    travel-optimized text generation using IBM Granite models.
    """

    # IBM Cloud SaaS regional ML endpoints (never use dataplatform.cloud.ibm.com)
    VALID_IBM_CLOUD_HOSTS = (
        "us-south.ml.cloud.ibm.com",
        "eu-de.ml.cloud.ibm.com",
        "eu-gb.ml.cloud.ibm.com",
        "jp-tok.ml.cloud.ibm.com",
        "au-syd.ml.cloud.ibm.com",
    )

    def __init__(self):
        self.api_key    = os.getenv("IBM_API_KEY")
        self.project_id = os.getenv("WATSONX_PROJECT_ID")
        self.model_id   = os.getenv("GRANITE_MODEL_ID", "ibm/granite-3-3-8b-instruct")
        self.url        = self._resolve_url(os.getenv("WATSONX_URL", ""))
        self._client    = None
        self._model     = None
        self._initialized   = False
        self._error_message = None

    @classmethod
    def _resolve_url(cls, raw: str) -> str:
        """
        Return a valid IBM Cloud SaaS ML endpoint.
        If the supplied URL is blank, wrong (e.g. dataplatform…), or a CPD
        hostname, fall back to the US-South default and log a warning.
        """
        default = "https://us-south.ml.cloud.ibm.com"
        url = (raw or "").rstrip("/")
        if not url:
            return default
        # Accept any of the known IBM Cloud ML hosts
        if any(host in url for host in cls.VALID_IBM_CLOUD_HOSTS):
            return url
        # Everything else (dataplatform.cloud.ibm.com, CPD clusters, …) is wrong
        logger.warning(
            "WATSONX_URL '%s' is not an IBM Cloud SaaS ML endpoint. "
            "Falling back to '%s'. "
            "Set WATSONX_URL to one of: %s",
            url, default, [f"https://{h}" for h in cls.VALID_IBM_CLOUD_HOSTS],
        )
        return default

    def initialize(self) -> bool:
        """Initialize the Watsonx.ai client and model. Returns True on success."""
        if self._initialized:
            return True

        if not self.api_key or self.api_key == "your_ibm_cloud_api_key_here":
            self._error_message = "IBM_API_KEY not configured in .env file"
            logger.warning(self._error_message)
            return False

        if not self.project_id or self.project_id == "your_watsonx_project_id_here":
            self._error_message = "WATSONX_PROJECT_ID not configured in .env file"
            logger.warning(self._error_message)
            return False

        try:
            credentials = Credentials(
                url=self.url,
                api_key=self.api_key,
            )
            self._client = APIClient(credentials)
            self._model = ModelInference(
                model_id=self.model_id,
                api_client=self._client,
                project_id=self.project_id,
                params={
                    GenParams.MAX_NEW_TOKENS: 2048,
                    GenParams.MIN_NEW_TOKENS: 20,
                    GenParams.TEMPERATURE: 0.7,
                    GenParams.TOP_P: 0.95,
                    GenParams.TOP_K: 50,
                    GenParams.REPETITION_PENALTY: 1.1,
                }
            )
            self._initialized = True
            logger.info(f"Watsonx.ai initialized — model: {self.model_id}")
            return True
        except Exception as e:
            self._error_message = f"Failed to initialize Watsonx.ai: {str(e)}"
            logger.error(self._error_message)
            return False

    @property
    def is_ready(self) -> bool:
        return self._initialized

    @property
    def status_message(self) -> str:
        if self._initialized:
            return f"Connected to IBM Watsonx.ai ({self.model_id})"
        return self._error_message or "Not initialized"

    def generate(self, user_message: str, conversation_history: list, trip_context: dict = None) -> str:
        """
        Generate a travel response from IBM Granite.

        Args:
            user_message: The current user message.
            conversation_history: List of {"role": "user"|"assistant", "content": str}
            trip_context: Optional dict with destination, budget, etc.

        Returns:
            Generated response string.
        """
        if not self.is_ready and not self.initialize():
            return self._get_demo_response(user_message)

        try:
            system_prompt = build_system_prompt(trip_context)
            messages = [{"role": "system", "content": system_prompt}]

            # Add conversation history (last 10 turns for context window management)
            for msg in conversation_history[-10:]:
                messages.append({"role": msg["role"], "content": msg["content"]})

            messages.append({"role": "user", "content": user_message})

            response = self._model.chat(messages=messages)
            content = response["choices"][0]["message"]["content"]
            return content.strip()

        except Exception as e:
            logger.error(f"Generation error: {e}")
            return self._get_demo_response(user_message)

    def generate_itinerary(self, params: dict) -> str:
        """Generate a detailed itinerary based on trip parameters."""
        prompt = f"""Create a detailed day-by-day travel itinerary with the following parameters:
- Destination: {params.get('destination', 'Not specified')}
- Duration: {params.get('duration', '7')} days
- Budget: {params.get('budget', 'Mid-range')}
- Travel Type: {params.get('travel_type', 'Solo')}
- Interests: {params.get('interests', 'Culture, food, sightseeing')}
- Start Date: {params.get('start_date', 'Flexible')}
- Special Requirements: {params.get('special_requirements', 'None')}

Please provide:
1. Day-by-day itinerary (morning, afternoon, evening)
2. Recommended accommodations
3. Must-try local foods
4. Estimated daily costs
5. Practical tips for each day
6. Total trip cost estimate
"""
        return self.generate(prompt, [], params)

    def generate_budget_estimate(self, params: dict) -> str:
        """Generate a detailed budget breakdown for a trip."""
        prompt = f"""Create a comprehensive budget breakdown for:
- Destination: {params.get('destination')}
- Duration: {params.get('duration')} days
- Budget Tier: {params.get('budget_tier', 'mid-range')}
- Number of Travelers: {params.get('travelers', 1)}

Include:
1. Flights (round trip estimate)
2. Accommodation per night × duration
3. Daily food budget
4. Local transport
5. Activities and entry fees
6. Shopping/souvenirs
7. Travel insurance estimate
8. Visa fees if applicable
9. Miscellaneous/emergency fund
10. TOTAL estimated cost

Also provide 3 money-saving tips specific to this destination.
"""
        return self.generate(prompt, [], params)

    def generate_destination_guide(self, destination: str) -> str:
        """Generate a comprehensive destination guide."""
        prompt = f"""Create a comprehensive travel guide for {destination} covering:
1. Overview and why visit
2. Top 10 must-see attractions
3. Best neighborhoods to stay in
4. Local cuisine highlights (5–8 must-try dishes/restaurants)
5. Getting around (transport options)
6. Day trip options
7. Best time to visit (month by month)
8. Practical info (currency, language, tipping culture, power outlets)
9. Safety tips and common scams to avoid
10. Hidden gems off the tourist trail
"""
        return self.generate(prompt, [], {"destination": destination})

    def _get_demo_response(self, user_message: str) -> str:
        """
        Fallback demo response when IBM credentials are not configured.
        Provides helpful guidance to configure the application.
        """
        return """**🔧 Demo Mode — IBM Watsonx.ai Not Connected**

I'm Voyager, your AI travel companion! To unlock full AI-powered travel planning, please:

1. **Get IBM Cloud credentials** (free at [cloud.ibm.com](https://cloud.ibm.com))
2. **Create a Watsonx.ai project** at [watsonx.ai](https://watsonx.ai)
3. **Update your `.env` file** with `IBM_API_KEY` and `WATSONX_PROJECT_ID`

---

**While you set that up, here's a quick travel tip:**

✈️ The best travel plans start with knowing your **budget**, **duration**, and **travel style**.

Try asking me:
- *"Plan a 7-day trip to Japan for $2000"*
- *"Best budget destinations in Southeast Asia"*
- *"Create a family itinerary for Paris"*

Once your IBM credentials are configured, I'll generate **personalized, AI-powered** travel plans just for you! 🌍"""
