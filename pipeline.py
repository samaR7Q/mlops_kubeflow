import kfp
from kfp import dsl

# Load components from YAML
load_op = kfp.components.load_component_from_file('components/load_data.yaml')
preprocess_op = kfp.components.load_component_from_file('components/preprocess_data.yaml')
train_op = kfp.components.load_component_from_file('components/train_model.yaml')
eval_op = kfp.components.load_component_from_file('components/evaluate_model.yaml')

@dsl.pipeline(
    name='Boston Housing Pipeline',
    description='A simple MLOps pipeline'
)
def boston_pipeline(url: str):
    # Step 1: Load
    load_task = load_op(url=url)
    
    # Step 2: Preprocess (Connect output of load to input of preprocess)
    preprocess_task = preprocess_op(input_csv=load_task.outputs['output_csv'])
    
    # Step 3: Train
    train_task = train_op(train_csv=preprocess_task.outputs['train_csv'])
    
    # Step 4: Evaluate
    eval_task = eval_op(
        test_csv=preprocess_task.outputs['test_csv'],
        model_pkl=train_task.outputs['model_pkl']
    )

if __name__ == '__main__':
    kfp.compiler.Compiler().compile(boston_pipeline, 'pipeline.yaml')