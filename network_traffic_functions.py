
import csv
from pprint import PrettyPrinter

pp = PrettyPrinter(width=60, sort_dicts=False)

def summarize_traffic(filename):
    records = []

    with open(filename, mode="r", newline="") as file:
        reader = csv.reader(file)
        header = next(reader)
        header = next(reader)


    # 2. Extract the records
        for row in reader:
            source, destination, protocol, bytes_transferred, latency = row[1], row[2], row [3], row[4], row[5]
            record = {
           'source': source,
           'destination': destination,
           'protocol': protocol,
           'bytes_transferred': bytes_transferred,
           'latency': latency
            }
            records.append(record)

    # 3. Initialize counters and accumulators
    valid_count = 0
    missing_count = 0
    invalid_count = 0
    total_bytes = 0
    valid_bytes_list = []

    # 4. Loop through and validate records

    for record in records:
        if record ['bytes_transferred']== '':
                missing_count += 1
                continue
        
        try:
                bytes_transferred = record["bytes_transferred"]
                bytes_transferred = int(bytes_transferred)
        
        except ValueError:
            invalid_count += 1
            continue
    
    # 5. Calculate statistics

        valid_count += 1
        total_bytes += bytes_transferred
        valid_bytes_list.append (bytes_transferred)
        minimum_bytes = min(valid_bytes_list)
        maximun_bytes = max(valid_bytes_list)
        average_bytes = total_bytes / len(valid_bytes_list)



    # 6. Return a dictionary with the results
    summary = {
    'total_number_of_records': len(records),
    "missing_records": missing_count,
    'invalid_count': invalid_count,
    'valid_count': valid_count,
    'total_bytes': total_bytes,
    'minimum_bytes': minimum_bytes,
    "maximum_bytes": maximun_bytes,
    'average_bytes': average_bytes
}

    return summary

result = summarize_traffic("network_traffic.csv")
pp.pprint(result)