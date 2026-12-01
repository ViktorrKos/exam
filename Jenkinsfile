pipeline {
    agent any
    environment {
        IMAGE_NAME = 'vkdevinfo/exam-days'
    }
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t $IMAGE_NAME:$BUILD_NUMBER -t $IMAGE_NAME:latest .'
            }
        }
        stage('Test') {
            steps {
                sh 'docker run --rm $IMAGE_NAME:latest python -m pytest -v'
            }
        }
        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                                 usernameVariable: 'DH_USER', passwordVariable: 'DH_PASS')]) {
                    sh 'echo "$DH_PASS" | docker login -u "$DH_USER" --password-stdin'
                    sh 'docker push $IMAGE_NAME:$BUILD_NUMBER'
                    sh 'docker push $IMAGE_NAME:latest'
                }
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker rm -f exam-days || true'
                sh 'docker run -d --name exam-days -p 5000:5000 $IMAGE_NAME:latest'
            }
        }
    }
}