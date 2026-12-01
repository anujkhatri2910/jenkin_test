pipeline { 
    agent any 
    stages { 
        stage('checkout') { 
            steps { 
                git url: 'https://github.com/anujkhatri2910/jenkin_test.git', branch: 'main'
                sh "ls -ltr" 
                echo 'Checkout completed.'
            } 
        } 
        stage('setup') { 
            steps { 
                sh "pip install -r requirements.txt"
                echo 'setup completed.' 
            } 
        }
        stage('test') { 
            steps { 
                sh "python test.py"
                echo 'test completed.' 
            } 
        }
    }
}        

    
