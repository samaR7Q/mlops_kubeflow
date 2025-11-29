pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.9'
    }
    
    stages {
        stage('Environment Setup') {
            steps {
                echo 'Stage 1: Setting up environment...'
                
                // Checkout code
                checkout scm
                
                // Install Python dependencies
                sh '''
                    python3 --version
                    pip3 install --upgrade pip
                    pip3 install -r requirements.txt
                '''
                
                echo 'Environment setup completed!'
            }
        }
        
        stage('Pipeline Compilation') {
            steps {
                echo 'Stage 2: Compiling Kubeflow pipeline...'
                
                // Compile components
                sh 'python3 src/pipeline_components.py'
                
                // Compile pipeline
                sh 'python3 pipeline.py'
                
                echo 'Pipeline compilation completed!'
            }
        }
        
        stage('Verification') {
            steps {
                echo 'Stage 3: Verifying generated files...'
                
                // Verify pipeline.yaml exists
                sh '''
                    if [ -f "pipeline.yaml" ]; then
                        echo "✓ pipeline.yaml generated successfully"
                        ls -lh pipeline.yaml
                    else
                        echo "✗ pipeline.yaml not found!"
                        exit 1
                    fi
                '''
                
                // Verify component YAMLs exist
                sh '''
                    echo "Checking component YAMLs..."
                    ls -lh components/
                    
                    for component in load_data preprocess_data train_model evaluate_model; do
                        if [ -f "components/${component}.yaml" ]; then
                            echo "✓ ${component}.yaml exists"
                        else
                            echo "✗ ${component}.yaml not found!"
                            exit 1
                        fi
                    done
                '''
                
                echo 'All verifications passed!'
            }
        }
    }
    
    post {
        success {
            echo '========================================='
            echo 'Pipeline executed successfully!'
            echo 'All stages completed without errors.'
            echo '========================================='
        }
        failure {
            echo '========================================='
            echo 'Pipeline execution failed!'
            echo 'Check the logs above for details.'
            echo '========================================='
        }
    }
}
