# 🌍 Public IP Finder CLI

A simple and fast command-line tool to discover your public IP address using the free `ipify.org` API.

---

## Features

-   **Instant Result:** Quickly fetches and displays your public IP.
-   **Lightweight:** No external libraries needed besides `requests`.
-   **Error Handling:** Gracefully handles network or connection issues.
-   **Simple:** The entire script is minimal and easy to understand.

---

## Setup and Usage

Follow these steps to get the tool running on your local machine.

### Prerequisites

-   Python 3.x

### Installation & Running

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/public-ip-finder.git](https://github.com/YOUR_USERNAME/public-ip-finder.git)
    cd public-ip-finder
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the necessary dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: You will need to create a `requirements.txt` file for this. See next step.)*


4.  **Run the script:**
    ```bash
    python get_ip.py
    ```

### Example Output


✅ Success!
🌍 Your Public IP Address is: XX.XX.XX.XX


**TL;DR:** Clone the repo, set up a virtual environment, install `requests`, and run `python get_ip.py` to see your public IP address.
