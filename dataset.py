# https://www.tensorflow.org/api_docs/python/tf/keras/datasets/mnist/load_data
import argparse
from tensorflow.keras.datasets import mnist
import numpy as np

def load_data():
  (_,_), (x_test,y_test) = mnist.load_data()

  # Pick one image
  i = 165
  img = x_test[i] #nmpy array
  digit_label = y_test[i]
  assert img.shape == (28,28)
  img = (img/255) #normalize
  print(digit_label)
  # print(img)
  #convert to single column array and
  return img

# GENERATE HEADER FILE
f_lit = lambda x: 'F_LIT(' + str(x) + '),'

def write_header(name, destination_file, img):
  #headers
  contents = '#ifndef ' + name + '_H\n'
  contents += '#define ' + name + '_H\n'
  contents += '#include <libfixed/fixed.h>\n'
  contents += '#include <libdnn/mem.h>\n\n'

  F_LIT_ARRAY = ''
  for i in range(28):
    for j in range(28):
      if img[i][j] == 0.0:
        F_LIT_ARRAY += f_lit(f"{img[i][j]}")
      else:
        F_LIT_ARRAY += f_lit(f"{img[i][j]:.12f}")
      F_LIT_ARRAY += '\n'

  # remove last comma
  F_LIT_ARRAY = F_LIT_ARRAY[:-2]

  contents += '__ro_hifram fixed input[1][28][28] = {' + F_LIT_ARRAY + '}; \n\n'

  contents += '#endif'

  # write contents
  with open(destination_file, 'w+') as f:
    f.write(contents)

def main(args):
  img = load_data()
  write_header('input', args.dest, img)
if __name__ == '__main__':
  parser = argparse.ArgumentParser()

  parser.add_argument(
    '--dest',
    type=str,
    help='Destination file')

  args = parser.parse_args()
  main(args)
