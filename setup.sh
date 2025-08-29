#!/bin/bash

# AI Fashion Stylist - Setup Script
# This script sets up the environment and installs dependencies

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_header() {
    echo -e "${BLUE}"
    echo "=================================================="
    echo "🚀 AI Fashion Stylist - Setup Script"
    echo "=================================================="
    echo -e "${NC}"
}

# Check if Python is installed
check_python() {
    print_status "Checking Python installation..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
        print_status "Python $PYTHON_VERSION found"
        
        # Check if version is 3.8 or higher
        if python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
            print_status "Python version is compatible"
        else
            print_error "Python 3.8 or higher is required"
            exit 1
        fi
    else
        print_error "Python 3 is not installed"
        print_warning "Please install Python 3.8 or higher"
        exit 1
    fi
}

# Create virtual environment
create_venv() {
    print_status "Creating virtual environment..."
    
    if [ -d "venv" ]; then
        print_warning "Virtual environment already exists"
        read -p "Do you want to recreate it? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            rm -rf venv
        else
            print_status "Using existing virtual environment"
            return
        fi
    fi
    
    python3 -m venv venv
    print_status "Virtual environment created successfully"
}

# Install dependencies
install_dependencies() {
    print_status "Installing dependencies..."
    
    source venv/bin/activate
    
    # Upgrade pip
    pip install --upgrade pip
    
    # Install requirements
    if [ -f "requirements.txt" ]; then
        pip install -r requirements.txt
        print_status "Dependencies installed successfully"
    else
        print_error "requirements.txt not found"
        exit 1
    fi
}

# Check API key
check_api_key() {
    print_status "Checking OpenWeatherMap API key..."
    
    if grep -q "API_KEY = \"447f7a65140471f0d3ed3443fdbd8729\"" weather.py; then
        print_warning "Default API key detected in weather.py"
        print_warning "For production use, please get your own API key from:"
        print_warning "https://openweathermap.org/api"
        print_warning "Then update the API_KEY variable in weather.py"
    else
        print_status "Custom API key detected"
    fi
}

# Test installation
test_installation() {
    print_status "Testing installation..."
    
    source venv/bin/activate
    
    if python -c "import flask, pandas, numpy, requests; print('✅ All dependencies imported successfully')"; then
        print_status "Installation test passed"
    else
        print_error "Installation test failed"
        exit 1
    fi
}

# Create startup script
create_startup_script() {
    print_status "Creating startup script..."
    
    cat > start.sh << 'EOF'
#!/bin/bash

# AI Fashion Stylist - Startup Script
echo "🚀 Starting AI Fashion Stylist..."

# Activate virtual environment
source venv/bin/activate

# Run the application
python app.py
EOF
    
    chmod +x start.sh
    print_status "Startup script created: ./start.sh"
}

# Main setup function
main() {
    print_header
    
    print_status "Starting setup process..."
    
    # Check Python
    check_python
    
    # Create virtual environment
    create_venv
    
    # Install dependencies
    install_dependencies
    
    # Check API key
    check_api_key
    
    # Test installation
    test_installation
    
    # Create startup script
    create_startup_script
    
    echo
    print_status "Setup completed successfully! 🎉"
    echo
    echo "To start the application:"
    echo "  ./start.sh"
    echo "  or"
    echo "  source venv/bin/activate && python app.py"
    echo
    echo "The application will be available at: http://localhost:5000"
    echo
    echo "For more information, see README.md"
}

# Run main function
main "$@" 