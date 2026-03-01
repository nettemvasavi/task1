# import the necessary modules and libraries
import json
import unittest
import datetime

# read the three json files
with open("./data-1.json", "r") as f:
    jsonData1 = json.load(f)

with open("./data-2.json", "r") as f:
    jsonData2 = json.load(f)

with open("./data-result.json", "r") as f:
    jsonExpectedResult = json.load(f)


# ---------- Helper Function ----------
# Convert ISO 8601 timestamp to milliseconds since epoch
def iso_to_epoch_ms(iso_string):
    dt = datetime.datetime.strptime(
        iso_string,
        "%Y-%m-%dT%H:%M:%S.%fZ"
    )
    epoch = datetime.datetime(1970, 1, 1)
    return round((dt - epoch).total_seconds() * 1000)


# ---------- Format 1 Conversion ----------
def convertFromFormat1(jsonObject):

    # split location string: country/city/area/factory/section
    locationParts = jsonObject["location"].split("/")

    result = {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": iso_to_epoch_ms(jsonObject["timestamp"]),
        "location": {
            "country": locationParts[0],
            "city": locationParts[1],
            "area": locationParts[2],
            "factory": locationParts[3],
            "section": locationParts[4],
        },
        "data": {
            "status": jsonObject["operationStatus"],
            "temperature": jsonObject["temp"],
        },
    }

    return result


# ---------- Format 2 Conversion ----------
def convertFromFormat2(jsonObject):

    result = {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": iso_to_epoch_ms(jsonObject["timestamp"]),
        "location": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "area": jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"],
        },
        "data": jsonObject["data"],
    }

    return result


# ---------- Main Dispatcher ----------
def main(jsonObject):

    # Format 1 has no "device" object
    if jsonObject.get("device") is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)


# ---------- Unit Tests ----------
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(
            result,
            jsonExpectedResult,
            "Converting from Type 1 failed",
        )

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(
            result,
            jsonExpectedResult,
            "Converting from Type 2 failed",
        )


if __name__ == "__main__":
    unittest.main()