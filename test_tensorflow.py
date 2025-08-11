import tensorflow as tf
#export TF_ENABLE_ONEDNN_OPTS=0  # For macOS/Linux
#set TF_ENABLE_ONEDNN_OPTS=0     # For Windows

# Create a constant tensor
hello = tf.constant('Hello, TensorFlow!')
print(hello.numpy())
