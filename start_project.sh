
#!/bin/bash
set -e

# Automatically detect the project directory
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Hadoop installation path
HADOOP_HOME="${HADOOP_HOME:-$HOME/hadoop-3.3.6}"

# Linux virtual environment Python
PYTHON_EXE="$PROJECT_DIR/.venv-linux/bin/python"

echo "=========================================="
echo "   NEWS MEDIA FRAUD DETECTION PROJECT"
echo "=========================================="

cd "$PROJECT_DIR"

export HADOOP_HOME
export HADOOP_CONF_DIR="$HADOOP_HOME/etc/hadoop"
export PATH="$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$PATH"

echo "[1/4] Checking Python environment..."

if [ ! -f "$PYTHON_EXE" ]; then
    echo "ERROR: Linux Python environment not found."
    echo "Please create .venv-linux and install requirements.txt."
    exit 1
fi

echo "[2/4] Starting Hadoop HDFS..."

if ! jps | grep -q NameNode; then
    start-dfs.sh
else
    echo "HDFS is already running."
fi

echo "[3/4] Starting Hadoop YARN..."

if ! jps | grep -q ResourceManager; then
    start-yarn.sh
else
    echo "YARN is already running."
fi

echo "Checking HDFS project data..."

if hdfs dfs -test -d /news_fraud; then
    echo "HDFS project data directory exists."
else
    echo "WARNING: /news_fraud directory not found in HDFS."
fi

echo "[4/4] Starting Flask application..."

echo "Dashboard: http://127.0.0.1:5000"
echo "Metrics:   http://127.0.0.1:5000/metrics"
echo "Press CTRL+C to stop Flask."

"$PYTHON_EXE" "$PROJECT_DIR/app.py"
