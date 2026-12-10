pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out project'
            }
        }

        stage('Python Setup') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }
    }

    post {
        success {
            echo 'All tests passed!'
        }
        failure {
            echo 'Build failed!'
        }
    }
}
