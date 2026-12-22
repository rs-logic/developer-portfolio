#include "bitcoin.h"
#include <nlohmann/json.hpp>
#include <cpr/cpr.h>

using json = nlohmann::json;

double getBitcoinPrice() {
	// sending HTTP GET request to CoinGecko API to retrieve the current price of Bitcoin in USD
	auto response = cpr::Get(
		cpr::Url{ "https://api.coingecko.com/api/v3/simple/price" },
		cpr::Parameters{ {"ids", "bitcoin"}, {"vs_currencies", "usd"} },
		cpr::Timeout{ 5000 }
	);

	// checking if the request was successful
	if (response.status_code != 200) {
		return -1;
	}

	try {
		// parsing the JSON response to extract the price of Bitcoin
		json data = json::parse(response.text);

		// checking if the JSON response contains the expected data
		if (!data.contains("bitcoin") || !data["bitcoin"].contains("usd")) {
			return -1;
		}

		// returning the price of Bitcoin in float
		return data["bitcoin"]["usd"].get<double>();
	}
	catch (...) {
		// if there was an error during JSON parsing, return -1 to indicate failure
		return -1;
	}
}