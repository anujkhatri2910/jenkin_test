pipeline {
    agent any

    environment {
        DB_HOST = '192.186.10.19'
        USERNAME = 'user2'
        PASSWORD = 'password2'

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
                echo "The databae host is: ${DB_HOST}"

                echo 'Setup completed.'
            }
        }

        stage('Validate Credentials') {
            steps {
                sh '''
                    test -n "$SERVER_CREDS_USR"
                    test -n "$SERVER_CREDS_PSW"
                '''
                echo "the databse username is :${USERNAME}"

                echo 'Credentials loaded successfully.'
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python test.py'
                echo 'Test completed.'
                echo "the database password is :${PASSWORD}"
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
