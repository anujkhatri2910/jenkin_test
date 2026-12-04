pipeline {
    agent any

    environment {
        DB_HOST = '192.168.1.100'
        USERNAME = 'admin'
        PASSWORD = 'password123'
    }

    options {
        skipDefaultCheckout()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -ltr'
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv

                    .venv/bin/python -m pip install --upgrade pip

                    .venv/bin/python -m pip install -r requirements.txt

                    .venv/bin/python -m pip list
                '''
                echo "The Database Host is: ${DB_HOST}"
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v --junitxml=test-results.xml
                '''
                echo "The username is: ${USERNAME}"
                echo "The password is: ${PASSWORD}"
                echo "Commit ID: ${env.GIT_COMMIT}"
            }
        }
    }

    post {
        always {
            junit testResults: 'test-results.xml',
                  allowEmptyResults: true
        }

        success {
            echo 'Pipeline completed successfully'
        }

        failure {
            echo 'Pipeline failed. Check console output'
        }
    }
}