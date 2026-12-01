pipeline {
    agent any

    environment {
        SERVER_CREDS = credentials('server-cred')
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -ltr'
                echo 'Checkout completed.'
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''

                echo 'Setup completed.'
            }
        }

        stage('Validate Credentials') {
            steps {
                sh '''
                    test -n "$SERVER_CREDS_USR"
                    test -n "$SERVER_CREDS_PSW"
                '''

                echo 'Credentials loaded successfully.'
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python test.py'
                echo 'Test completed.'
            }
        }
    }

    post {
        success {
            echo 'Pipeline executed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
