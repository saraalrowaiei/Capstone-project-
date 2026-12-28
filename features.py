from urllib.parse import urlsplit, urlunsplit
import ipaddress
import tldextract

domain_extractor = tldextract.TLDExtract(
    suffix_list_urls=(),
    include_psl_private_domains=True
)

NORMALIZATION_VERSION = "www-root-v1"


# Normalize URLs
def normalize_url(url):

    url = url.strip()
    parsed = urlsplit(url)
    hostname = parsed.hostname

    if not hostname or parsed.scheme.lower() not in ["http", "https"]:
        raise ValueError("Invalid URL")

    if any(char.isspace() for char in url):
        raise ValueError("Invalid URL")

    _ = parsed.port
    netloc = parsed.netloc

    try:
        ipaddress.ip_address(hostname)
        is_ip = True
    except ValueError:
        is_ip = False

    if not is_ip:
        prefix, separator, hostport = netloc.rpartition("@")
        host, colon, port = hostport.partition(":")
        host = host.lower()

        domain_info = domain_extractor(host.rstrip("."))
        registered = domain_info.top_domain_under_public_suffix

        if registered and host.rstrip(".") == registered:
            host = "www." + host

        netloc = prefix + separator + host + colon + port

    path = parsed.path or "/"

    return urlunsplit((
        parsed.scheme.lower(),
        netloc,
        path,
        parsed.query,
        parsed.fragment
    ))


# Extract URL features
def extract_features(url):

    url = normalize_url(url)
    parsed_url = urlsplit(url)

    hostname = parsed_url.hostname or ""
    path = parsed_url.path

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    domain_info = domain_extractor(hostname)
    subdomain = domain_info.subdomain if not has_ip else ""

    num_subdomains = len(subdomain.split(".")) if subdomain else 0

    suspicious_keywords = [
        "login", "verify", "secure",
        "account", "update", "password"
    ]

    has_keyword = int(
        any(word in url.lower() for word in suspicious_keywords)
    )

    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "path_length": len(path),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(char.isdigit() for char in url),
        "num_at": url.count("@"),
        "num_question_marks": url.count("?"),
        "num_equal_signs": url.count("="),
        "num_slashes": url.count("/"),
        "uses_https": int(parsed_url.scheme.lower() == "https"),
        "has_ip_address": has_ip,
        "num_subdomain_parts": num_subdomains,
        "has_suspicious_keyword": has_keyword
    }

    # Feature engineering
    features["digit_ratio"] = (
        features["num_digits"] / features["url_length"]
    )

    features["hostname_ratio"] = (
        features["hostname_length"] / features["url_length"]
    )

    features["path_ratio"] = (
        features["path_length"] / features["url_length"]
    )

    features["special_char_count"] = (
        features["num_at"] +
        features["num_question_marks"] +
        features["num_equal_signs"] +
        features["num_hyphens"]
    )

    return features