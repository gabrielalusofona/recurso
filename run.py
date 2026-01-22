import utils
import numpy as np
import torch


''' For multi label classification, use BCELoss or BCEWithLogitsLoss.'''

batch_size = 2
num_classes = 11
loss_fn = torch.nn.BCELoss()

outputs_before_sigmoid = torch.randn(batch_size, num_classes)
sigmoid_outputs = torch.sigmoid(outputs_before_sigmoid)
target_classes = torch.randint(0, 2, (batch_size, num_classes))  # randints in [0, 2).

loss = loss_fn(sigmoid_outputs, target_classes.float())

# alternatively, use BCE with logits, on outputs before sigmoid.
loss_fn_2 = torch.nn.BCEWithLogitsLoss()
loss2 = loss_fn_2(outputs_before_sigmoid, target_classes.float())
assert round(loss.item(), 3) == round(loss2.item(), 3)

# data = utils.load_data()

#
# test_img = data['test_X'][:]
# test_class = data['test_masks'][:]
#
# img = data['test_X'][1]
# img = np.expand_dims(img, axis=0)
# utils.images_to_pic('test_set.png', (img * 255).astype(np.uint8), width=1)
# utils.compare_masks('test_compare.png', test_class, test_class, width=20)
# utils.overlay_masks('test_overlay.png', np.expand_dims(test_img[0], axis=0), np.expand_dims(test_class[0], axis=0), width=1)
