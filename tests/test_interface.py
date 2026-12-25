import unittest

from oc_dlinterface.dlbuild_worker_interface import DLBuildQueueClient, DLBuildQueueServer
from oc_dlinterface.dlupload_worker_interface import UploadWorkerClient, UploadWorkerServer


class InterfaceTest(unittest.TestCase):
    def _check(self, client, server, queue):
        self.assertEqual(queue, client.default_queue_name)
        self.assertEqual(queue, server.default_queue_name)
        self.assertEqual(client.published, server.published)
        for method in server.published:
            # must be declared by the interface itself, not inherited from the queue library
            self.assertIn(method, vars(server))
            self.assertTrue(callable(getattr(server, method)))

    def test_dlbuild(self):
        self._check(DLBuildQueueClient, DLBuildQueueServer, "cdt.dlbuild.input")

    def test_dlupload(self):
        self._check(UploadWorkerClient, UploadWorkerServer, "cdt.dlupload.input")


if __name__ == "__main__":
    unittest.main()
